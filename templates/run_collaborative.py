#!/usr/bin/env python3
"""Run a collaborative valuation on the Finagle checkout beside this repo.

Uses that checkout as it is. Does not fetch, merge, clone, or check out
another commit. Does not apply a post-run factor and does not write a
company report. The valuation section markdown is numbers from the result.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from forecastcheck.collaborative import (  # noqa: E402
    check_request,
    prepare_scenario,
    render_valuation_section,
    scenario_updates,
)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request", required=True, help="Path to valuation_request JSON")
    parser.add_argument("--finagle", required=True, help="Path to the existing Finagle checkout")
    parser.add_argument("--out", required=True, help="Directory for the result files")
    args = parser.parse_args(argv)

    request_path = Path(args.request)
    request = json.loads(request_path.read_text())
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    forecast = _sibling_forecast(request_path)
    errors = check_request(request, forecast)
    if errors:
        _write_result(out, request, {"ok": False, "errors": errors})
        print("\n".join(errors), file=sys.stderr)
        return 1

    finagle = Path(args.finagle).resolve()
    if str(finagle) not in sys.path:
        sys.path.insert(0, str(finagle))
    from finagle.agent.catalog import describe_inputs
    from finagle.agent.schema import iter_leaves
    from finagle.agent.sources import build_baseline
    from finagle.agent.update import update_case

    describe_inputs()
    commit = subprocess.check_output(
        ["git", "-C", str(finagle), "rev-parse", "HEAD"], text=True
    ).strip()
    baseline = build_baseline(
        request["ticker"], user_agent=os.environ.get("FINAGLE_SEC_USER_AGENT")
    )
    result = {
        "ticker": request.get("ticker"),
        "version": request.get("version"),
        "finagle_commit": commit,
        "run_at": datetime.now(timezone.utc).isoformat(),
        "scenarios": {},
    }
    if not baseline.get("ok"):
        result["ok"] = False
        result["error"] = baseline.get("error")
        result["unread_charts"] = baseline.get("unread_charts")
        _write_result(out, request, result)
        print(result["error"], file=sys.stderr)
        return 1

    case0 = baseline["case"]
    result["fetched"] = _fetched(case0)
    for name in request["scenarios"]:
        updates = scenario_updates(request, name)
        record = prepare_scenario(request, name, case0, updates)
        case = copy.deepcopy(case0)
        for key, value in updates["plain"].items():
            case[key] = value
        leaves = _stamp_baseline(updates["leaves"], case)
        run = update_case(case, leaves, run=True)
        ran = run.get("case") or case
        run["defaults_filled"] = [
            path for path, node in iter_leaves(ran) if node.get("source") == "assumption"
        ]
        if record is not None:
            run["cash_share_adjustments"] = record
        result["scenarios"][name] = run
        case_name = "case_%s_%s.json" % (name, request.get("version") or "v")
        (out / case_name).write_text(json.dumps(ran, indent=2, default=str))

    write_notebooks(out, result)
    attach_year_columns(result)
    _write_result(out, request, result)
    failed = any(not (item or {}).get("ok") for item in result["scenarios"].values())
    return 1 if failed else 0


def _sibling_forecast(request_path):
    """Load forecast.json beside the request, or in the ticker folder above collab/."""
    for folder in (request_path.parent, request_path.parent.parent):
        path = folder / "forecast.json"
        if path.is_file():
            return json.loads(path.read_text())
    return None


def _stamp_baseline(leaves, case):
    """Year-0 figures need the baseline fiscal year."""
    baseline = case.get("baseline") if isinstance(case.get("baseline"), dict) else {}
    date = baseline.get("date") if isinstance(baseline.get("date"), dict) else {}
    period = date.get("value")
    currency = None
    for node in baseline.values():
        if isinstance(node, dict) and node.get("currency"):
            currency = node["currency"]
            break
    stated = leaves.get("baseline")
    if isinstance(stated, dict) and period:
        for node in stated.values():
            if isinstance(node, dict) and "value" in node and "source" in node:
                node.setdefault("basis", "fiscal_year")
                node.setdefault("period_end", period)
                if currency:
                    node.setdefault("currency", currency)
    return leaves


def _fetched(case):
    market = case.get("market") or {}
    rates = case.get("rates") or {}
    price = market.get("price") if isinstance(market.get("price"), dict) else {}
    shares = market.get("shares") if isinstance(market.get("shares"), dict) else {}
    risk_free = rates.get("risk_free") if isinstance(rates.get("risk_free"), dict) else {}
    inflation = rates.get("inflation") if isinstance(rates.get("inflation"), dict) else {}
    baseline = case.get("baseline") or {}
    wc = baseline.get("wc") if isinstance(baseline.get("wc"), dict) else {}
    dwc = baseline.get("dwc") if isinstance(baseline.get("dwc"), dict) else {}
    return {
        "price": price.get("value"),
        "price_date": price.get("as_of"),
        "rf": risk_free.get("value"),
        "rf_date": risk_free.get("as_of"),
        "inflation": inflation.get("value"),
        "inflation_date": inflation.get("as_of"),
        "inflation_source": inflation.get("source"),
        "shares": shares.get("value"),
        "shares_source": shares.get("source"),
        "wc": wc.get("value"),
        "wc_source": wc.get("source"),
        "dwc": dwc.get("value"),
        "dwc_source": dwc.get("source"),
    }


YEAR_COLUMNS = (
    "revenue", "ebitda", "sbc", "da", "interest", "income_pretax", "nol",
    "income_taxable", "tax_cash", "tax", "capex", "MnA", "dDebt", "dwc",
    "fcf", "fcfe", "fcff", "buybacks", "dividend", "cash", "cashBS", "noa",
    "equity", "debt", "EV", "wacc", "firm", "shares", "price",
    "value_per_share", "value_per_share_DDM",
)


def attach_year_columns(result):
    """Save the year-statement columns from each scenario notebook.

    Replays the notebook with the spreadsheet call removed and keeps every
    column the base-case year statement looks up. A replay error is recorded
    on the scenario and does not discard the valuation.
    """
    import contextlib
    import io

    scenarios = (result or {}).get("scenarios") or {}
    for scenario in scenarios.values():
        if not isinstance(scenario, dict):
            continue
        code = scenario.get("notebook_code")
        if not code:
            continue
        cols, error = _replay_year_columns(str(code), contextlib, io)
        scenario["per_year_from_notebook_replay"] = {
            "label": "replay of notebook_code with display_fin skipped",
            "cols": cols,
            "error": error,
        }


def _replay_year_columns(code, contextlib, io):
    lines = [line for line in code.splitlines() if "display_fin" not in line]
    namespace = {}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile("\n".join(lines), "<notebook>", "exec"), namespace)
        tables = [value.fin for value in namespace.values() if hasattr(value, "fin")]
        if not tables:
            return None, "replay produced no fin table"
        fin = tables[0]
        missing = [key for key in YEAR_COLUMNS if key not in fin.columns]
        cols = {
            key: [float(value) for value in fin[key]]
            for key in YEAR_COLUMNS
            if key in fin.columns
        }
        error = ("missing columns: " + ", ".join(missing)) if missing else None
        return cols, error
    except Exception as exc:
        return None, "%s: %s" % (type(exc).__name__, exc)


def write_notebooks(out, result):
    """Write Finagle's notebook script for each scenario. Does not run it."""
    version = (result or {}).get("version") or "v"
    scenarios = (result or {}).get("scenarios") or {}
    written = []
    for name, scenario in scenarios.items():
        if not isinstance(scenario, dict):
            continue
        code = scenario.get("notebook_code")
        if not code:
            continue
        path = Path(out) / ("notebook_%s_%s.py" % (name, version))
        text = code if str(code).endswith("\n") else str(code) + "\n"
        path.write_text(text, encoding="utf-8")
        written.append(path)
    return written


def _write_result(out, request, result):
    version = request.get("version") or "v"
    (out / ("valuation_result_%s.json" % version)).write_text(
        json.dumps(result, indent=2, default=str)
    )
    if result.get("scenarios") is not None:
        (out / "valuation_section.md").write_text(render_valuation_section(result, request))


if __name__ == "__main__":
    sys.exit(main())
