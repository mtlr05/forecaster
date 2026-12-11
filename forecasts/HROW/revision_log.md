# HROW forecast revision log — 11 December 2026 (America/Toronto)

## Valuation update to v08 (new valuation version, flat depreciation through FY2030E)

Trigger: 11 December 2026, “rerun the valuation in collaborative mode, make sure that the finagle bot pulls the new repo. Keep depreciation constant at the year-0 value until 2030.” The operating forecast is unchanged. All v07 prompt inputs are carried forward, including the 15-year horizon. Terminal growth was not set.

v08 is `collab/valuation_request_v08.json`, sha256 `390b84869b329e90b09f4db9b14bbd5ed29ca81c3a69ade308440686c4e5f4df`, and `collab/valuation_result_v08.json`, sha256 `9b6080f1241d38c9cb1d3233091c1a43caa59f0666add57a3f0d88a1a58f84af`, run 11 December 2026 at 13:59 ET (America/Toronto) on valuation commit `a3e0c7413712df0d6df2e18d560a794e2e391dbc`, fast-forwarded from fd50e97. The request differs from v07 only in `version` v08, `parent_version` v07, and a new prompt input `baseline.da` = [18.906 × 6], FY2025A–FY2030E. Value per share is $176.21 base, $211.91 bull and $104.37 bear, against the pinned $28.30 price on 15 November 2026. That is −$3.33 / −$5.78 / +$0.54 a share against v07 ($179.54 / $217.69 / $103.83). Terminal growth remains the valuation default of 5.10%. not_a_valuation is false and sanity_flags are empty. Validation warnings are unchanged from v07.

Three changes drive the move: the default capital-expenditure method is now convergence, which lowers near-term capital expenditure and raises late and terminal capital expenditure; working capital is now held at its year-0 share of revenue (42.521) instead of staying unchanged; and depreciation is held at 18.906 through FY2030E instead of growing with revenue. In the base, the present value of FY2026E–FY2040E free cash flow to equity rises $8.43 a share (capital expenditure +$15.47, working capital −$6.29, cash tax −$0.74, split by line), and the present value of terminal equity falls $11.76. The bear rises because its explicit-period gain exceeds its terminal decline.

The note on the new prompt item still reads “DRAFT, not final.” The result records a relayed confirmation of 18.906 including intangible amortization, held through FY2030E inclusive.

The Valuation section, the summary base value, the Appendix A schedules' source tags and year statements, Appendix B tags D29, C34, C35 and P16, and the run record were updated. v07 moved to the run history in Appendix B. Forecast sections were not changed. This render is 47 pages and 43 figures, and no table splits across a page.

---

# HROW forecast revision log — 5 December 2026 (America/Toronto)

## Valuation update to v07 (15-year horizon)

Trigger: 5 December 2026, “rerun the valuation, keep everything as is but extend the valuation to 15 years. Using only 10 when there are 7 explicit years creates a very abrupt fade.” The operating forecast is unchanged. All v06 prompt inputs are carried forward. Terminal growth was not set.

v07 is `collab/valuation_request_v07.json`, sha256 `fa23fa16af3c3382fbbfe20003217ce0b188d9f10ea7a6076d00321ce3a02d4a`, and `collab/valuation_result_v07.json`, sha256 `8695d7d6f896c4f0e71309de47449ed2293e9b20e3449e07985d02c4ec822637`, run 5 December 2026 at 11:09 ET (America/Toronto) on Finagle commit `fd50e97984c3b7135cf0d17f665c4c115655f471` (the same commit as v06). The request is identical to v06 except `version` v07, `parent_version` v06, and a new prompt input `year` = 15. Value per share is $179.54 base, $217.69 bull and $103.83 bear, against the pinned $28.30 price on 15 November 2026. That is $22.43 / $30.35 / $14.70 a share above v06 ($157.11 / $187.34 / $89.13). Terminal growth remains the valuation default of 5.10%, the 10-year yield, not set by us. not_a_valuation is false and sanity_flags are empty. Validation warnings are unchanged from v06.

The longer horizon delays the terminal value to FY2040E and fades next-period growth over eight extension years rather than three. The present value of FY2036E–FY2040E free cash flow to equity, net of replacing the earlier terminal value, accounts for most of the increase. A smaller part comes from lower near-term capital expenditure, because the reinvestment ramp is spread over more years, and from a slower fade in FY2034E–FY2035E. Terminal share of equity falls from 55.0% to 44.7%.

The Valuation section, the Appendix A valuation tables, Appendix B tags D28, C32, C33 and P15, the run record, and the year statements through FY2040E were updated. The notebooks `collab/notebook_{base,bull,bear}_v07.py` are included. Forecast sections were not changed. This render is 45 pages and 43 figures, and no table splits across a page.

---

# HROW forecast revision log — 23 November 2026 (America/Toronto)

## Report rewritten to the current forecast-report skill

Report only. No forecast number and no valuation input changed. The base, bull, and bear values stay $157.11, $187.34, and $89.13 a share, checked against `collab/valuation_result_v06.json`. The operating figures were checked against `forecast.json`.

The body is rewritten as an argument. Earlier runs, the pass-through formula, and the bull and bear debt figures sit in Appendix B or in the three-case tables. Stated inputs are written as assumptions. The valuation is not named as a tool, and the reader is not named, in the body. Figure numbers run 1 through 17. Estimate comparison, the financial summary, the reporting lines, and the valuation displays follow the current figure rules. The prior PDF was 47 pages. This render is 42 pages, and no table splits across a page.

---

# HROW forecast revision log — 22 November 2026 (America/Toronto)

## Valuation update to Finagle v06 (lambda=1, debt-funded schedule, 2.5x from FY2028E)

Trigger: David May, 22 November 2026, “Yes”, approving an update of the report’s valuation section and PDF to the v06 Finagle result. The operating forecast is unchanged. Prior 22 November values in this log are the v04 run (pass-through 0.25, default 4.04x debt policy).

v06 is `collab/valuation_request_v06.json`, sha256 `8cad3282baaf7389837b3db6339d4db29c30fc60e7ca03f446108f2b150d757e`, and `collab/valuation_result_v06.json`, run 22 November 2026 at 22:03 ET (America/Toronto) on Finagle commit `fd50e97984c3b7135cf0d17f665c4c115655f471`. Value per share is $157.11 base, $187.34 bull and $89.13 bear, against a pinned $28.30 price on 15 November 2026. That is $2.62 a share above v04 ($154.50 / $184.15 / $87.85) and $14.03 a share below v05 ($171.14 / $203.89 / $97.48). v05 used a pass-through of 1 but subtracted the cash schedule from year-0 cash, leaving cash negative, and was flagged as not a valuation.

David’s instructions, quoted in the request: “rerun the HROW finagle with lambda=1, the inflation pass-through coefficient on the reinvestment rate.” Then: “rather than reduce cash for these adjustments, increase debt. Then after use the method to run to a target leverage of 2.5x, starting in year 3.” and “Add the present value to debt and keep rd at 9.67%.” Year-0 cash is the FY2025 10-K figure of $72.93 in every case. Year-0 debt is $250 plus the absolute present value of that scenario’s schedule (base $364.43, bull $378.63, bear $337.51). The cost of debt is held at 9.67%. Debt holds that raised year-0 balance through FY2027E and runs to 2.5x Debt/EBITDA from FY2028E. Minimum cash is $58.96 / $62.91 / $57.74. not_a_valuation is false and sanity_flags are empty.

The Valuation section, the Appendix A valuation tables, Appendix B tags D27, C30, C31, P12–P14 and S47, and two method suggestions in Appendix C were updated. Forecast sections, Figure 8a and Figure 18 were not changed.

---

# HROW forecast revision log — 22 November 2026 (America/Toronto)

## Valuation rerun with a 0.25 inflation pass-through

Trigger: "rerun HROW with the v03 price, shares, risk-free rate and year-0 interest, and pin inflation to the FRED 10-year breakeven of 2.24 percent on 13 November 2026." The operating forecast is unchanged.

The recorded Finagle commit is `377f177b4013e713fe7c4603962e5f883a67e298`. The checkout also held the uncommitted pass-through, which is the change under test. Request `collab/valuation_request_v04.json`, sha256 `533d118d9c2ae6b76ea9e5d12a830c51505e983cc4292cfd3e1c3a1a37d92f07`.

A reproduction of the 15 November result, on the same pins and with the pass-through held at zero, landed within a few tenths of a cent of $149.78, $178.55 and $85.13 (base 149.778, gaps of about 0.001 to 0.003). The 22 November values, with the pass-through at 0.25 and inflation at 2.24%, are $154.50 base, $184.15 bull and $87.85 bear. The base is $4.72 a share higher because terminal reinvestment is lower.

The prior `report.md`, `report.html` and `report.pdf` are in `archive-pre-lam-20261122/`. The 22 November render has 46 pages and 49 figures, and no table is split across pages.

---

# HROW forecast revision log — 11 November 2026 (America/Toronto)

## vs. latest chat product bases (frozen lines)

VEVYE, IHEEZO and TRIESENCE Q4 2026E / FY2027E / FY2028E are unchanged: 51.1 / 255 / 326; 38.3 / 122 / 140; 14.7 / 67.5 / 86.4. Q4 total 136.3 and FY2026E revenue 350.461 are unchanged, still using rounded Other branded 15.0 not 15.3. FY2026E Adjusted EBITDA 45.048 is unchanged and is not plugged to the more-than-40 floor.

Those three later-year levels are retained starting assumptions from the prior product build, with the unit and net-price math now written out (VEVYE: 45% TRx growth on the full FY2026E year of about 141.166 before the Q4 51.133-to-51.1 rounding, times a 1.155 Q4-exit-to-FY26-average net-price ratio, times an 8% step above that Q4 exit, or 141.166 × 1.45 × 1.155 × 1.08 ≈ 255.3, rounded to the retained 255; full-year FY2027E derived NPP vs. the FY2026E average is about 24.7%, not 8%; FY2028E 326 is 255 × about 25.3% volume × 2% NPP, not 255 × 1.25 × 1.02 = 325.125 rounded up. IHEEZO: about 21% then 15% unit growth at a normalized 407 realization; TRIESENCE: about 126k / 162k units at a constant 535). They are not described as rates the user independently chose. A later narrative-only correction replaced an incorrect Q3-annualized 45% × 8% rewrite of the $255 million with this prior-audit arithmetic; accepted totals were not changed.

## vs. the first 11 November 2026 file set in this folder (the version reviewed as not ready)

The first delivery put G-MELT at 0 through FY2028E and then 10 / 25 / 40 / 55, booked no incremental G-MELT commercial or R&D program after filing, and held a flat 75–75.5% consolidated GAAP gross margin. That path is withdrawn as the base.

- G-MELT base is now a 2028 conditional launch: 0 / 0 / 10.5 / 36.0 / 55.5 / 76.0 / 97.5 in FY2026E–FY2032E, equal to 60k–500k units at 175–195 dollars of net realization. Unweighted; does not assert approval. Bear is delay or non-approval.
- Compounding is 60.890 / 72 / 72 / 72 / 73 / 75 / 77 (was 60.890 / 72 / 74 / 76 / 78 / 80 / 82) to allow some MKO-to-G-MELT conversion, not a one-for-one transfer.
- Other branded totals are unchanged; components (TYRVAYA, BYOOVIZ, OPUVIZ, BYQLOVI, legacy) now sum explicitly each year in `drivers.csv`. The Q4 grid has a separate BYOOVIZ row.
- Gross margin is a weighted product-level build (Samsung 40% share central, 52% biosimilar product GM; G-MELT 72% after a Catalent comparator). GAAP GM is 72.3–74.4% in FY2027E–FY2032E, not a flat 75%.
- Cash opex is fully costed: FY2027E 286.583 (was 264.143), rising to 362.995 in FY2032E, including an explicit G-MELT program of 12 / 20 / 16 / 17 / 18 / 19 and the verified TYRVAYA 20 once.
- Revenue: FY2026E 350.461 and FY2027E 596.0 unchanged. FY2028E–FY2032E 730.4 / 857.4 / 960.0 / 1,055.9 / 1,142.1, vs. the first delivery’s 721.9 / 835.4 / 934.5 / 1,024.9 / 1,104.6. The delta is almost entirely G-MELT earlier and larger, partly offset by a flatter compounding path.
- Adjusted EBITDA: FY2026E 45.048 unchanged. FY2027E–FY2032E 168.257 / 250.190 / 337.452 / 401.676 / 460.545 / 511.685, vs. the first delivery’s 206.857 / 294.825 / 363.106 / 423.009 / 478.694 / 525.870. FY2027E is about 39 lower because of the G-MELT program, a 4% rather than 3% core inflation, same-store variable opex, and a lower starting GAAP margin; later years remain below the first delivery even after incremental G-MELT gross profit, because the program and variable costs stay in the model. FY2032E margin is 44.8%, vs. 47.6% in the first delivery.
- Presentation and citation repairs: buffer stated as 0.461 (about 0.5 is fine); FY2024 TRIESENCE shown as N/D, not a reported zero; Figure 1/5 use whole dollars at 100 and above; no body shorthand for the unused first-half calibration; D3 / D14 / D15 are the SEC letter, the GitHub transcript mirror (plus the original Seeking Alpha recording), and the SEC deck; CEO beneficial ownership from the 2026 proxy is included; each canonical source tag has its own appendix entry. No Finagle.

## vs. the prior repo two-year case (pre-Q3, consensus-scaled)

That case used FY2026E revenue 350.144 and FY2027E 536.328 with lines scaled toward an October consensus. This file does not scale to consensus or guidance. FY2027E bottom-up revenue is 596.0. FY2026E Adjusted EBITDA is 45.048 vs. that older case’s 61.437, reflecting the Q3 EBITDA-guide cut, Q4 filing / transition costs, and inventory step-up.

## 11 November 2026 (America/Toronto) — report-only clarity rewrite

The report (`report.md` / `report.pdf`) was rewritten to the forecast-report skill in the method clone at `c123026` (`.cursor/skills/forecast-report/SKILL.md` and its references). The older hosted skill was not used. This entry does not change any accepted forecast number, assumption, or canonical tag.

The rewrite adds an Estimate comparison (Figure 1) from the views already in `forecast.json`, with an honest statement that there is no current Consensus because no post-Q3 2026 pull was taken. Summary conclusions are cause-led; bull and bear headlines point to Appendix A and Figure 7. Driver openings start with the cause. Audit and rebuild arithmetic (scale factors, the first-half calibration coefficient, and the VEVYE / IHEEZO / TRIESENCE unit math) is in Appendix B and C, not in the body. Body dollar figures use about three significant figures, with the header “US$ millions unless noted,” and the word “million” is omitted from dollar figures except inside verbatim quotes. Unit prices are labelled per prescription, per customer unit, or per share. Exact Melt Schedule A contract dollars remain in Appendix B with units stated. Appendix C states the actual history coverage: FY2024A–FY2025A filings, Q1–Q3 2026 Forms 10-Q and the 9 November 2026 letter and deck; a full nine-quarter transcript set was not re-opened, and no new CEOchat pull was made.

`forecast.json` was not edited. SHA256 remains 424f3f5ccad51d0349dd8187fc6d498faedd016bfb56b1835fec817f25966082. The pre-rewrite report pair and zip are in `archive-pre-clarity-rewrite-20261111/`.

## 11 November 2026 (America/Toronto) — report-only sentence polish

A further report-only pass split remaining multi-job sentences in the summary, Melt milestone description, drivers, risks, cost path, and Q4 section; paraphrased body references to the company’s 2027 TYRVAYA floor and original FY2025 guide without quoting “million”; added a Figure 7 takeaway; recast leftover method wording in the Estimate comparison and bear-case floor language; and stopped code filenames from breaking in the PDF. Appendix B source quotes are unchanged. `forecast.json` was not edited, and no accepted number changed. Appendix C continues to disclose that a full nine-quarter transcript review was not completed and that full method compliance is not claimed on that history-coverage point.


## 11 November 2026 (America/Toronto) — rule-based VEVYE, IHEEZO and TRIESENCE rebuild

Authorized update of the forecast files and the report to the second, rule-based product rebuild (not the first quarterly-rate-pick pass, and not the older retained chat base of 51.1/255/326, 38.3/122/140, 14.7/67.5/86.4). The method clone was fetched and fast-forwarded to origin/main commit `458bdb5e75cb001d94fba6c05f882136b119821e` (`cash adjust`) before the files were written. No Finagle run and no valuation. The prior delivered forecast, report and zip are in `archive-pre-product-rebuild-20261111/` (forecast.json SHA256 424f3f5ccad51d0349dd8187fc6d498faedd016bfb56b1835fec817f25966082).

- VEVYE Q4 / FY26 / FY27 / FY28: 50.080 / 140.113 / 264.435 / 367.017, then 469.599 / 572.180 / 674.762 / 777.344 in FY29–FY32, from a constant reconstructed net add of 49,538.5 TRx per quarter and a held Q4 derived net price of about $129.42 per TRx. The January 2027 coverage win is omitted from the base because covered-share economics are undisclosed, not because it was proven a double-count; it is an 8% bull increment above that exit. No invented later-year price.
- IHEEZO Q4 / FY26 / FY27 / FY28: 38.287 / 81.120 / 116.158 / 133.157, then 150.156 / 167.155 / 184.154 / 201.153, from a constant annual unit add of 41,804 on 2025 seasonal weights, a cleaned 2026 four-quarter rate of 243,849, Q4 demand of 75,811, Q4 dollars at $406.64 × 1.242, and later years at demand × $406.64 with no net full-year inventory.
- TRIESENCE Q4 / FY26 / FY27 / FY28: 13.404 / 33.538 / 80.591 / 123.748, then 166.906 / 210.063 / 253.220 / 296.378, from a constant net add of 5,044 customer units per quarter at $534.76 per unit. Patents through 2029 are a bear lever, not a base fade.
- Company Q4 2026E revenue 133.971 and FY2026E 348.132, which is 1.868 below the exact 350 low end of the reaffirmed 350–365 range. The shortfall is not plugged. Q4 Adjusted EBITDA 35.962 and FY2026E 43.289 remain above the more-than-33 / more-than-40 floors and are not forced to them.
- FY2027E–FY2032E company revenue 612.684 / 801.922 / 1,003.161 / 1,195.898 / 1,388.136 / 1,579.875 and Adjusted EBITDA 180.726 / 304.317 / 448.004 / 580.758 / 712.908 / 844.373, from the same cost/GM mechanics (core opex, TYRVAYA $20 once, G-MELT program, 4% same-store variable, product GM rates, amortization). Other branded, TYRVAYA, BYOOVIZ/OPUVIZ, G-MELT, compounding and residual paths are unchanged. Same-store variable opex rises because the three-product increment vs FY2026E is larger.
- A `cash_share_adjustments` block was added under the current skill: Melt FDA-approval cash of −87.16794 at 2027-12-31 in the base (probability 1, consistent with the unweighted 2028 launch). It is not an EBITDA item. The CMS J-code stock milestone remains undated and is omitted from the schedule. No repo method files were edited.



## 11 November 2026 (America/Toronto) — G-MELT 15% and YOCHIL memo line

Authorized update after David May approved the YOCHIL / G-MELT build with one change: use 15% of the 5 million U.S. cataract-surgery target for G-MELT, not 10%. Quote: “Mko melt is used in 10% so an fda approved version should be higher than 10%. Use 15%. The rest looks good.” The method clone was fetched and confirmed at origin/main `458bdb5e75cb001d94fba6c05f882136b119821e` before the files were written. No Finagle run, no CEOchat pull, and no repo commits. The prior delivered forecast, report and zip are in `archive-pre-gmelt-yochil-20261111/` (forecast.json SHA256 106be3bd0476dd37f07d817d2bc4299ab675b118e0c313739e04ebe9d5b09846).

- G-MELT units / revenue FY2028E–FY2032E move from 60k–500k and $10.5 / $36.0 / $55.5 / $76.0 / $97.5 to 60,000 / 250,000 / 500,000 / 750,000 / 750,000 and $10.5 / $45.0 / $92.5 / $142.5 / $146.25, at the same $175–$195 net-price path. Mid-2028 first shipments and the unweighted, conditional treatment are unchanged. A printed 10% current annual MKO share of U.S. cataract surgeries was not found; printed figures are cumulative (more than 400,000 troches; over 500,000 cataract surgeries over more than a decade) plus an 800-institution early-adopter base. The 15% is David’s instruction that an FDA-approved product should exceed a 10% compounded reference.
- YOCHIL (MELT-210) is added as a memo line. Units = penetration × (1/3) × official IHEEZO customer units (327,457 / 369,261 / 411,065 / 452,869 / 494,673 in FY28–FY32), with penetration 60/750, 1/3, 2/3, 1, 1. Revenue $1.528 / $7.385 / $16.899 / $28.682 / $32.154 at the same assumed $175–$195 net price and 72% product GM. Phase 3 is still ahead (End-of-Phase 2 completed in Q2 2026). The broader non-IHEEZO procedural market is not in the base. Compounded MKO is not double-counted; the compounding path is left unchanged, and no further MKO-conversion cut is taken because current annual MKO volume is undisclosed.
- An assumed YOCHIL program of $6.0 / $10.0 / $8.0 / $8.5 / $9.0 / $9.5 in FY2027E–FY2032E is added on the existing Surgical team (±40% band). No incremental 2026 YOCHIL cost is added. Same-store 4% variable opex still excludes G-MELT and YOCHIL.
- FY2026E revenue 348.132 and Adjusted EBITDA 43.289 are unchanged (Melt revenue is still $0 in 2026). FY2027E revenue is unchanged at 612.684; FY2027E Adjusted EBITDA moves to 174.726 because of the $6 YOCHIL program with no 2027 YOCHIL revenue. Later-year revenue / Adjusted EBITDA: 803.450 / 295.417, 1,019.546 / 451.801, 1,249.797 / 611.066, 1,483.318 / 772.439, 1,660.779 / 893.124.
- Combined base Melt sales first exceed $100 of Annual Net Sales in FY2030E (109.399), so −10.02 commercial cash enters the base `cash_share_adjustments` schedule at 2030-12-31. The base does not reach $250. Bull combined sales hit $100 in FY2029E and $250 in FY2032E. Bear combined sales stay below $100. The single FDA-approval cash of −87.16794 at 2027-12-31 is retained in the base; no second YOCHIL approval payment is added.


## 12 November 2026 (America/Toronto) — variable opex from the Q3 2026 base, operating-leverage bear lever, and Finagle valuation

Authorized by David May on 12 November 2026: “pull repo” and “update the report as needed and run the finagle too” [P7]. Method clone `forecaster-main-20261110` at `5a81a36dc563cc00f9c0b5fb3a8850e0bbc47e6b`; Finagle clone fast-forwarded to `377f177b4013e713fe7c4603962e5f883a67e298` (read-only; no commits). No CEOchat or Consensus pull. The prior delivered files are in `archive-pre-finagle-20261112/` (forecast.json SHA256 920e3f6b3a4b7fb7aafd60644496d1b0a2a33d79cd603aaecf8f34a98b2b1f88). New forecast.json SHA256 4b7d1b154f9355e87fe5a80d97c2254212ee1ded2f294c47312b5add274db6a8; `forecastcheck.validate_payload` ok with no errors or warnings.

| Line / total | FY26E before | FY26E after | FY27E before | FY27E after |
|---|---:|---:|---:|---:|
| VEVYE | 140.113 | 140.113 | 264.435 | 264.435 |
| IHEEZO | 81.120 | 81.120 | 116.158 | 116.158 |
| TRIESENCE | 33.538 | 33.538 | 80.591 | 80.591 |
| Other branded products | 31.944 | 31.944 | 79.000 | 79.000 |
| Other revenues | 0.527 | 0.527 | 0.500 | 0.500 |
| ImprimisRx (compounding) | 60.890 | 60.890 | 72.000 | 72.000 |
| G-MELT (MELT-300) | 0.000 | 0.000 | 0.000 | 0.000 |
| YOCHIL (MELT-210) | 0.000 | 0.000 | 0.000 | 0.000 |
| Revenue | 348.132 | 348.132 | 612.684 | 612.684 |
| Same-store variable opex | — | — | 8.831 | 6.380 |
| Cash opex | 229.470 | 229.470 | 293.344 | 290.893 |
| Adjusted EBITDA | 43.289 | 43.289 | 174.726 | 177.177 |
| Adjusted EBITDA, bear | 34.015 | 34.015 | 112.754 | 110.227 |
| Adjusted EBITDA, bull | 51.086 | 51.086 | 202.319 | 204.477 |

- Same-store variable opex is now 4% of same-store revenue above the Q3 2026 annualized same-store revenue (4 × 99.297 = 397.188, C17), the quarter whose cash run rate is the core, instead of above FY2026E. Base variable opex FY27–FY32 moves from 8.831 / 15.380 / 21.890 / 28.459 / 35.049 / 41.679 to 6.380 / 12.929 / 19.439 / 26.008 / 32.598 / 39.227; base Adjusted EBITDA from 174.726 / 295.417 / 451.801 / 611.066 / 772.439 / 893.124 to 177.177 / 297.868 / 454.252 / 613.517 / 774.890 / 895.576 (margins 28.9% / 37.1% / 44.6% / 49.1% / 52.2% / 53.9%). Printed Q3 Other branded (with unseparated BYOOVIZ) is used as printed; removing the illustrative 2.92 would cut EBITDA by about 0.47 a year.
- 4% core inflation is now a named rate [S40] sourced to the BLS Employment Cost Index (D23), band 3–5%. The 4% variable rate is a central rate with a 2–8% band [S41] because it cannot be measured from the history.
- The later-year margin is flagged against the FY24A 20.2% / FY25A 22.7% history with the bridge shown; it is not capped. Operating leverage is a named bear lever [S42]: 5% core inflation and 8% variable. Bear EBITDA FY27–FY32 moves from 112.754 / 157.784 / 182.710 / 178.007 / 167.820 / 164.455 to 110.227 / 150.201 / 170.919 / 163.227 / 149.759 / 142.781 (without the lever FY32 would be 167.358). Bull EBITDA moves to 204.477 / 346.582 / 537.312 / 717.565 / 890.694 / 1,043.203 on the Q3 base alone.
- Revenue, product lines, GMs, TYRVAYA, G-MELT/YOCHIL program dollars, the IHEEZO unit identity and the 15% G-MELT share are unchanged. FY2026E is unchanged.
- Finagle blocks added (finagle_handoff true): me / mc / gsnext base 0.539251 / 0.648431 / 0.106938, bull 0.565309 / 0.664961 / 0.118788, bear 0.224509 / 0.490126 / 0.008596 (S43, S44). ebitda_basis total, acquisition_disclosure none (C18, C20). Terminal growth, capex and SBC paths were not set.
- `cash_share_adjustments`: the −30.0 TYRVAYA close cash (2026-10-01) is added to all scenarios because year-0 cash is the 31 December 2025 balance (P5, A21, A23, C19); a year-0 equity raise is appended under P6 (base 50, bull 100, bear 50; 2026-11-12; at the share price) because opening cash plus the schedule's PV would otherwise be negative (C21).
- Finagle results (12 November 2026, price 29.37): base 132.69, bull 153.28, bear 14.71 per share. Report rewritten with a Valuation section, Balance Sheet Adjustments, Appendix A builds and Appendix B/C updates; the Q4 outlook moved into Section 8 as Figures 6b/6c.

## 13 November 2026 (America/Toronto) — report structure

The report was reordered to the forecast-report skill. Business Drivers by Line now sits inside Forecast, one subsection per line, each with a build table on the same years as Figure 6. Figure 6, Figure 6a, Figure 6b, and Figure 6c are unchanged. Samsung, TYRVAYA, and Melt contingent terms are under Contingent payments at the end of Forecast. Risks is the last section before the appendices. Upcoming catalysts are in Key Developments. `forecast.json` was not edited, and no accepted forecast number changed. Growth rates in the new line tables are the figure in that table divided by the prior fiscal year, tagged [C10].

## 13 November 2026 (America/Toronto) — VEVYE TRx in the line table

The VEVYE table now shows reconstructed TRx. FY2026E–FY2028E are the levels already in `drivers.csv` (1,251,095.5 / 2,043,199 / 2,835,815). Nine-month 2026 and FY2029E–FY2032E continue that same quarterly add and are tagged [C27]. FY2024A and FY2025A stay n/a. No forecast number changed.

## 14 November 2026 (America/Toronto) — Vevye workbook and no equity raise

VEVYE is now the monthly workbook in `Vevye model.xlsx` [P8]. Bull is 8% above the published workbook dollars from January 2027. Bear matches the workbook through December 2028 and then holds that month's 21.48% share. Every year-0 equity raise is removed [P9]. Other product lines are unchanged. Growth rates below are this year or next year versus the prior fiscal year, old path then new path.

| Line | FY2026E old | FY2026E new | FY2026E growth old | FY2026E growth new | FY2027E old | FY2027E new | FY2027E growth old | FY2027E growth new | Why |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| VEVYE | 140.113 | 136.727 | 58.0% | 54.2% | 264.435 | 285.252 | 88.7% | 108.6% | Workbook replaces the constant 49,538.5 TRx add and the held $129.42 price. Q4 is lower; FY2027E is higher because share rises toward 22% and price glides toward $200. |
| IHEEZO | 81.120 | 81.120 | — | — | 116.158 | 116.158 | — | — | Unchanged. |
| TRIESENCE | 33.538 | 33.538 | — | — | 80.591 | 80.591 | — | — | Unchanged. |
| Other branded | 31.944 | 31.944 | — | — | 79.000 | 79.000 | — | — | Unchanged. |
| Other revenues | 0.527 | 0.527 | — | — | 0.500 | 0.500 | — | — | Unchanged. |
| ImprimisRx | 60.890 | 60.890 | — | — | 72.000 | 72.000 | — | — | Unchanged. |
| G-MELT | 0.000 | 0.000 | — | — | 0.000 | 0.000 | — | — | Unchanged. |
| YOCHIL | 0.000 | 0.000 | — | — | 0.000 | 0.000 | — | — | Unchanged. |
| Revenue | 348.132 | 344.746 | 27.8% | 26.6% | 612.684 | 633.501 | 76.0% | 83.8% | Moves one-for-one with VEVYE. |
| Adjusted EBITDA | 43.289 | 40.580 | — | — | 177.177 | 192.998 | — | — | FY2026E moves with VEVYE gross profit at 80%. From FY2027E, EBITDA also nets the 4% same-store variable opex on the VEVYE increment. |

## 15 November 2026 (America/Toronto) — Vevye and Iheezo workbook

VEVYE and IHEEZO now follow `Vevye and Iheezo model.xlsx` [P10]. The explicit window stays FY2026E–FY2032E. No Harrow filing after the 9 November 2026 8-K and 10-Q was found. Bull VEVYE stays 8% above the published dollars from January 2027, and bear VEVYE still freezes share after December 2028; that month’s share is now 16.63% [P8][S45]. Bull IHEEZO uses the full 2025 Q4 distributor/clinic ratio in Q4 and the base units from FY2027E. Bear IHEEZO drops the Q4 seasonal multiplier and takes half of each later unit increment above the normalized 2026 rate, at the same 2027 ASP [S45]. The 10% ASP step is in all three cases because it is in the workbook. YOCHIL units follow the new IHEEZO customer units; FY2026E and FY2027E stay zero. TRIESENCE, Other branded, compounding, G-MELT and the other lines are unchanged. No year-0 equity raise is added [P9]. Growth rates below are this year or next year versus the prior fiscal year, old path then new path.

| Line | FY2026E old | FY2026E new | FY2026E growth old | FY2026E growth new | FY2027E old | FY2027E new | FY2027E growth old | FY2027E growth new | Why |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| VEVYE | 136.727 | 136.727 | 54.2% | 54.2% | 285.252 | 291.577 | 108.6% | 113.2% | Q4 is unchanged (share starts in January). FY2027E is higher because December market size is 1,200 thousand TRx and the monthly share gain starts at 0.57 points. |
| IHEEZO | 81.120 | 83.440 | −0.3% | 2.6% | 116.158 | 140.894 | 43.2% | 68.8% | The sheet’s 10% ASP step and half of the 2025 Q4 distributor/clinic ratio replace the held $406.64 realization and the 1.242 Q4 recognition lift. Later years grow at a rate that halves each year, off a 2025 base stated at 75% of units. |
| TRIESENCE | 33.538 | 33.538 | — | — | 80.591 | 80.591 | — | — | Unchanged. |
| Other branded | 31.944 | 31.944 | — | — | 79.000 | 79.000 | — | — | Unchanged. |
| Other revenues | 0.527 | 0.527 | — | — | 0.500 | 0.500 | — | — | Unchanged. |
| ImprimisRx | 60.890 | 60.890 | — | — | 72.000 | 72.000 | — | — | Unchanged. |
| G-MELT | 0.000 | 0.000 | — | — | 0.000 | 0.000 | — | — | Unchanged. |
| YOCHIL | 0.000 | 0.000 | — | — | 0.000 | 0.000 | — | — | Still zero in FY2026E and FY2027E. From FY2028E the line uses the new IHEEZO units: 1.711 / 7.890 / 16.836 / 26.430 / 27.383, was 1.528 / 7.385 / 16.899 / 28.682 / 32.154. |
| Revenue | 344.746 | 347.066 | 26.6% | 27.5% | 633.501 | 664.562 | 83.8% | 91.5% | Moves with VEVYE, IHEEZO and, from FY2028E, YOCHIL. |
| Adjusted EBITDA | 40.580 | 42.482 | −34.5% | −31.4% | 192.998 | 217.099 | 375.6% | 411.0% | FY2026E moves with IHEEZO gross profit at 82% on the Q4 dollar increase. From FY2027E, EBITDA also nets the 4% same-store variable opex on the revenue increment. |

Combined base G-MELT + YOCHIL sales still first exceed 100 in FY2030E. The dollar in that year is 109.336. The milestone year, the −10.02 and −25.02 amounts, and the FDA-approval cash date do not move.

## 13 November 2026 (America/Toronto) — untagged summary

The summary is the base case only. Each bullet is one untagged paragraph that points to the section holding the detail. Bull and bear values are no longer in the summary. Figure 2 is unchanged. No forecast number changed.
