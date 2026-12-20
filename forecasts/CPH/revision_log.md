# CPH revision log

USD millions. Update of 19 December 2026 versus the 29 October 2026 case. Growth is versus FY25A (FY26E) and FY26E (FY27E). Consensus pull: Yahoo Finance via yfinance, 19 December 2026 [E1]. Filings since the last revision: Q3 2026 report and release (12 November 2026), Q3 call (13 November 2026), Health Canada Natroba approval (10 December 2026).

| Line | Year | Old | New | Change | Growth old -> new | Why |
|---|---|---:|---:|---:|---|---|
| Natroba (U.S. product) | FY26 | 28.976 | 26.950 | -2.026 | −3.4% -> −10.1% | Nine-month Natroba -9.8% YoY on Medicaid covered lives (A25); FY27 held flat (S4); lower Consensus total. |
| Natroba (U.S. product) | FY27 | 32.689 | 27.588 | -5.101 | +12.8% -> +2.4% | Nine-month Natroba -9.8% YoY on Medicaid covered lives (A25); FY27 held flat (S4); lower Consensus total. |
| Canadian product portfolio | FY26 | 19.278 | 17.962 | -1.316 | +14.0% -> +6.2% | Public listings in B.C., Quebec, Alberta (G3); lower Consensus total and spot FX. |
| Canadian product portfolio | FY27 | 23.271 | 20.226 | -3.045 | +20.7% -> +12.6% | Public listings in B.C., Quebec, Alberta (G3); lower Consensus total and spot FX. |
| Licensing (U.S.) | FY26 | 3.756 | 4.641 | +0.885 | +5.7% -> +30.6% | Nine-month licensing +17.5% on partner shipments (G4); FY27 -5% (S6). |
| Licensing (U.S.) | FY27 | 3.761 | 4.513 | +0.752 | +0.1% -> −2.8% | Nine-month licensing +17.5% on partner shipments (G4); FY27 -5% (S6). |
| Revenue | FY26 | 52.010 | 49.553 | -2.457 | +3.1% -> −1.8% | Yahoo Consensus 19 Dec 2026 (E1) converted at 1.4426 (C1), versus 1.3622 before. |
| Revenue | FY27 | 59.721 | 52.327 | -7.394 | +14.8% -> +5.6% | Yahoo Consensus 19 Dec 2026 (E1) converted at 1.4426 (C1), versus 1.3622 before. |
| Adj. EBITDA | FY26 | 31.064 | 28.659 | -2.405 | +10.7% -> +2.1% | Cost build on Consensus revenue; Q3 cash opex 3.120 (C5) versus 2.857 in the prior case. |
| Adj. EBITDA | FY27 | 36.484 | 29.523 | -6.961 | +17.4% -> +3.0% | Cost build on Consensus revenue; Q3 cash opex 3.120 (C5) versus 2.857 in the prior case. |

## Valuation v02 and report, 19 December 2026

Forecast files unchanged: `forecast.json` sha256 f48ccb245f28b9603340aade9b77c5f8652260c194a6a7e1a15c6cff576d2652.

| Item | v01 (29 Oct 2026) | v02 (19 Dec 2026) | Why |
|---|---:|---:|---|
| Base value per share (US$) | 10.08 | 9.28 | Lower Consensus and FX-converted revenue and EBITDA; medium-term organic growth 1.89% vs 5.00%; inflation pass-through 1, capex convergence and revenue-based working capital; offset by non-capital losses 135.637 (cash tax zero through FY2032E). |
| Bull / bear (US$) | 11.53 / 8.92 | 9.99 / 8.32 | Same changes. |
| Base (C$, at 1.4426) | — | 13.39 | Spot FX 18 Dec 2026. |
| Non-capital losses | 0 | 135.637 | Stated assumption [P2]. |
| Inflation pass-through | 0 (default) | 1 | Stated assumption [P1]. |
| Expected inflation | default | 2.00% | Breakeven fetch timed out; 2.14% sensitivity gives base 9.39 (+0.11). |

Report: `report.md`, `report.html`, `report.pdf` and `layout_checks.json` written with the forecast-report skill at forecaster bbab102. Base case in the main report; bull and bear in Appendix A. Figures 1–15. The v01 → v02 comparison is in the Valuation section, as requested for this update; the skill otherwise keeps earlier runs out of the body.

## Valuation v03 and report, 19 December 2026

Forecast files unchanged: `forecast.json` sha256 f48ccb245f28b9603340aade9b77c5f8652260c194a6a7e1a15c6cff576d2652. All v02 files in `collab/` unchanged.

| Item | v02 (19 Dec 2026) | v03 (19 Dec 2026) | Why |
|---|---:|---:|---|
| Year-0 EBITDA | 25.835 (Yahoo: operating income + D&A + SBC) | 28.057 (stated assumption [P3], FY2025 adjusted EBITDA [A3_2]) | Year-0 EBITDA set to the forecast's adjusted EBITDA so the valuation EBITDA path matches the forecast. |
| Base value per share (US$ / C$ at 1.4426) | 9.28 / 13.39 | 9.99 / 14.42 | Higher EBITDA path; FY2027E handoff margin 56.4% vs 52.0%. |
| Bull (US$ / C$) | 9.99 / 14.41 | 10.76 / 15.52 | Same change. |
| Bear (US$ / C$) | 8.32 / 12.00 | 8.95 / 12.92 | Same change. |
| Default debt leverage | 0.21308 | 0.19621 | Valuation default recomputed on the higher EBITDA. |
| Cash tax | Zero through FY2032E (base) | Zero through FY2031E; partial 0.19 in FY2032E (base) | Losses used one year earlier on higher EBITDA. |
| Terminal FY2035E capex / D&A (base) | 15.3 / 10.6 | 16.3 / 11.3 | Convergence on higher EBITDA. |

Report: `report.md`, `report.html`, `report.pdf` and `layout_checks.json` rebuilt with the forecast-report skill at forecaster bbab102 from `collab/valuation_result_v03.json` only (D14 repointed to v03; new [P3] with Appendix B entry). The v01 comparison block and its two tables were removed from the Valuation section, since the skill keeps earlier runs out of the body. 24 pages (was 25); year statement alone on landscape page 12.
