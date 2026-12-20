# Collaborative run

This file applies only when the user asks for a joint valuation. The request then carries `"mode": "collaborative"`. A forecast on its own does not use this file.

The Forecaster writes the operating path. The user may state any values for this valuation. Those values are `prompt_inputs`: the same explicit numbers go to Finagle and into the report, tagged `[P]`, with the user's words and date. Precedence is the user's values, then the Forecaster, then Finagle's defaults. A joint run adds no rules of its own. One-off numbers from an earlier company are not defaults.

## What each side provides

The Forecaster provides, for each scenario:

- `baseline.revenue` and `baseline.ebitda`, the year-0 figures `forecast.sales_growth` and `forecast.ebitda_growth` compound from. Copy them from `organic.revenue` and `organic.ebitda` at `baseline_period` in `forecast.json`. If the case has no `organic` block, copy them from `totals`.
- `forecast.sales_growth` and `forecast.ebitda_growth`, one rate per explicit year
- `forecast.ebitda_basis` (`organic` or `total`)
- `forecast.acquisition_disclosure` and `acquisitions`, only for deals the forecast includes
- `forecast.margin_path.me`, `.mc`, and `.gsnext`
- `cash_share_adjustments`, copied from `forecast.json`. Milestone payments the company owes, similar contingent cash outside EBITDA, and equity offerings. An empty base list means none. Bull and bear use their own list when it differs. A missing scenario uses the base list.

`me` is the last explicit year's EBITDA divided by revenue. A value the user states for `me`, `mc`, or `gsnext` replaces the Forecaster's when the case runs. Record the user's value as `[P]` with their words and date. Keep the Forecaster's own value in the request.

`prompt_inputs` holds only what the user stated for this valuation. It may be empty. Each item has a path, a value (a list written out year by year), `applies_to`, a quote, and a date. Nothing is inferred from an earlier valuation.

Finagle supplies price, shares, the risk-free rate, expected inflation, the cost of equity, terminal growth, year-0 working capital, and the other year-0 figures except revenue and EBITDA, unless the user stated one. A stated one is a `prompt_inputs` item. The request does not carry price, shares, the risk-free rate, expected inflation, the cost of equity, terminal growth, or year-0 working capital unless that quote is present. Working capital is held at its year-0 share of revenue when that balance loads, and is left unchanged when it does not. The inflation pass-through defaults to 0.25. A stated pass-through is a `prompt_inputs` item on `rates.lam`. A user-stated `baseline.revenue` or `baseline.ebitda` replaces the Forecaster's when the case runs. Keep the Forecaster's own value in the request.

A stated year-0 cash balance or share count is the opening figure, before the schedule. The runner then discounts the schedule at the cost of equity and adds the present value to that cash and the new shares to that share count. Set `includes_adjustments` true on the prompt item when the user says the stated cash or the stated share count already includes these items. That side is not added again. A stated price or a stated cost of equity is used for the discount and for an offering that has no price of its own.

Do not set a capex path or a stock-comp path unless the user stated one. Stock comp inside the cost build defines EBITDA. It is not a stock-comp forecast.

Values the user may state, and that the forecast does not choose, are listed in [templates/case_template.json](../../../templates/case_template.json).

## Request

The Forecaster writes `valuation_request_vNN.json` in the run folder. Commit it only if the user asks.

```json
{
  "mode": "collaborative",
  "ticker": "<TICKER>",
  "version": "vNN",
  "parent_version": null,
  "forecast_commit": "<sha or uncommitted>",
  "scenarios": ["base"],
  "forecaster": {
    "base": {
      "baseline.revenue": {"value": 0, "tag": "A", "cite_id": "A1", "evidence": "..."},
      "baseline.ebitda": {"value": 0, "tag": "A", "cite_id": "A2", "evidence": "..."},
      "forecast.sales_growth": {"value": [], "tag": "C", "cite_id": "C1", "evidence": "..."}
    }
  },
  "prompt_inputs": [],
  "cash_share_adjustments": {"base": []},
  "post_finagle": null
}
```

`forecaster` is copied from `forecast.json`. Each leaf is a tagged fact. `prompt_inputs` is copied unchanged from what the user stated. `cash_share_adjustments` is copied unchanged from `forecast.json`. `post_finagle` stays null unless the user stated an adjustment for this company, for example `{"factor": 0.90, "label": "dilution", "quote": "...", "date": "YYYY-MM-DD"}`. Every change is a new version.

## Order

1. Build or refresh `forecast.json` as usual. `pytest` passes.
2. Write the request. Copy `baseline.revenue` and `baseline.ebitda` from the forecast. Copy `prompt_inputs` unchanged. Copy `cash_share_adjustments` from the forecast.
3. Check the request: every prompt item has a quote and a date, the Forecaster block matches `forecast.json`, including year-0 revenue and EBITDA, `cash_share_adjustments` matches `forecast.json`, and price, shares, the risk-free rate, expected inflation, the cost of equity, terminal growth, and year-0 working capital appear only with a user quote.
4. On the Finagle checkout already beside this repo, call `describe_inputs`, then `build_baseline(ticker)`. Lay the Forecaster leaves, then `prompt_inputs`, onto the case with `update_case` after `build_baseline`. For each item on the schedule, `t` is the number of years from the price date to the item's date, and zero when the date is already past. The discount factor is `1 / (1 + cost of equity) ^ t`. A cash item's present value is its amount times its probability times that factor. An equity item is issued at today's price unless it states a price. Its proceeds are shares times that price, or its shares are proceeds divided by that price, and the same factor discounts the proceeds. The probability-weighted proceeds are added to year-0 cash. The probability-weighted shares are added to the current share count. Only those two opening inputs change. `build_baseline` drops a year-0 leaf that has no fiscal-year basis, so `run_collaborative.py` stamps `baseline.revenue`, `baseline.ebitda`, and any other `baseline.*` leaf to the baseline year. `validate_case` errors or missing fields stop the scenario. `run_case` runs once per scenario. The result records the Finagle commit, every leaf Finagle filled by default, and the worked schedule: opening cash and shares, each item's present value and new shares, and the adjusted totals. An empty or absent schedule leaves cash and shares untouched.
5. Write the report's valuation section from `valuation_result_vNN.json` only. The result file's value is the raw value. Apply `post_finagle` in the report when the request has one, and show raw and adjusted side by side, tagged `[P]` with the user's date.

Cursor uses the Finagle checkout it already has. It does not clone Finagle and does not pull. The Grok Bot's Finagle side fast-forwards its own clone to `origin/main` before the run (`git fetch`, then `git merge --ff-only`) and records the commit. If that fast-forward fails, it stops. It does not reset.

A prompt list, including a stock-comp list, uses Finagle source `prompt`. A full list whose source is `assumption` is cut back to year 0.

`forecast.acquisition_disclosure` is an object. The leaf is `.status`.

## Result

`valuation_result_vNN.json` carries `ticker`, `version`, `finagle_commit`, `run_at`, and `fetched` (price, price date, risk-free rate, rate date, inflation, inflation date, inflation source, shares, shares source, working capital, its source, the year-0 working-capital change, and its source). Each scenario keeps `run_case`'s own keys and adds `defaults_filled`, the leaves whose source is `assumption`. The runner also writes `notebook_<scenario>_vNN.py` into the run folder. That file is Finagle's notebook script for rerunning the case. The runner does not execute it.

The valuation section of the report lists:

- the raw value per share, and the adjusted value when `post_finagle` is set
- the Balance Sheet Adjustments subsection, from the worked schedule on the result
- every prompt input, tagged `[P]` with its date
- `defaults_filled`, sanity flags, and validation warnings, in the result's own words
- the fetched market inputs and the Finagle commit
