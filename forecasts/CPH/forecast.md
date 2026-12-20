# Cipher Pharmaceuticals Inc. (TSX: CPH)

## Status and open items

Version: refreshed operating path, 19 December 2026, built on forecaster `main` bbab102. It replaces the 29 October 2026 case (FY26E revenue 52.010, adjusted EBITDA 31.064; FY27E revenue 59.721, adjusted EBITDA 36.484). New base: FY26E revenue 49.553 [E1], adjusted EBITDA 28.659 [C10_2]; FY27E revenue 52.327 [E1_2], adjusted EBITDA 29.523 [S7].

Open:
- The joint valuation request `collab/valuation_request_v02.json` carries the operating leaves, `rates.lam = 1` [P] and the cash and share schedule. It does not carry `baseline.nol`. Cipher's audited non-capital losses were US$135.637M at 31 December 2025 [A19]. collaborative-run.md puts in `prompt_inputs` only what the user stated, and the NOL was not stated for CPH. Adding it needs a decision before the run.
- Natroba Canada: Health Canada approved it on 10 December 2026 [G5]. No launch date or amount was given, so no dollars are added. It sits inside the Canadian portfolio line.
- The 15% Absorica LD Canada royalty (Sun award) is still unrecognized and not estimable [A26]. It is not in revenue.
- Report: `report.md` / `report.pdf` follow once the forecast is reviewed; the valuation section is written from the v02 result.

Resume: `python3 build_forecast.py` rebuilds `forecast.json` and `build_summary.json`; `python3 write_docs.py` rewrites this file and `revision_log.md`; `python3 build_request.py` writes the v02 request. Check with `forecastcheck.validate_payload` and `pytest` from the repo root, and `check_request` for the request. Source documents are in `sources/`.

Explicit window FY2026E–FY2027E (kept from the prior case; Consensus covers FY2026 and FY2027 only, and there is no guidance). Year 0 is FY2025. **Currency: USD millions** [A1]. Every number carries a tag and a numbered source id pointing to **Numbered sources** at the end.

## History window (Q3 2024 – Q3 2026)

| Quarter | Natroba (U.S.) | Canadian portfolio | Licensing (U.S.) | Revenue | Adj. EBITDA |
|---|---:|---:|---:|---:|---:|
| Q3 2024 | 5.480 [A] | 3.835 [A] | 1.055 [A] | 10.370 [A] | 4.086 [A] |
| Q4 2024 | 6.470 [A] | 4.002 [A] | 1.350 [A] | 11.822 [A] | 4.966 [A] |
| Q1 2025 | 6.679 [A] | 4.605 [A] | 0.735 [A] | 12.019 [A] | 6.186 [A] |
| Q2 2025 | 7.765 [A] | 4.138 [A] | 1.478 [A] | 13.381 [A] | 7.586 [A] |
| Q3 2025 | 8.100 [A] | 3.973 [A] | 0.760 [A] | 12.833 [A] | 7.317 [A] |
| Q4 2025 | 7.446 [A] | 4.191 [A] | 0.581 [A] | 12.218 [A] | 6.968 [A] |
| Q1 2026 | 6.898 [A] | 4.493 [A] | 1.114 [A] | 12.505 [A] | 7.710 [A] |
| Q2 2026 | 6.289 [A] | 4.628 [A] | 1.150 [A] | 12.067 [A] | 6.842 [A] |
| Q3 2026 | 7.139 [A] | 4.333 [A] | 1.228 [A] | 12.700 [A] | 7.237 [A] |

Q4 2024 and Q4 2025 line figures are FY less nine months [C2]. Line sources: segment notes in D10 (Q3 2024 comparatives), D1 (FY2024, FY2025), D9 (Q1 2026), D8 (Q2 2026), D2 (Q3 2026). Quarterly adjusted EBITDA [A11]. Nine reported quarters are covered. The Q3 2026 call transcript was read [D4]; earlier calls were read for the prior case.

## Lines

One segment; revenue is disclosed by geography and type [A5]. Three lines, as in the prior case: **Natroba (U.S. product: Natroba plus authorized generic Spinosad)**, the **Canadian product portfolio** (Epuris plus Actikerall, Brinavess, Aggrastat, Vaniqa, Durela), and **U.S. licensing** (Absorica and Lipofen). Natroba Canada, once launched, belongs in the Canadian portfolio line [G5].

## Base forecast

| Line | FY24A | FY25A | YoY | 9M 2026A | Q4 2026E | FY26E | FY27E | GM used (Q4, FY27) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Natroba (U.S. product) | 11.950 [A2] | 29.990 [A2_2] | +151.0% [C2] | 20.326 [A5] | 6.624 [S1] | 26.950 [C6] | 27.588 [S4] | 86.0% [A13] |
| Canadian product portfolio | 14.790 [A2_3] | 16.907 [A2_4] | +14.3% [C2_2] | 13.454 [A5_2] | 4.508 [S2] | 17.962 [C6_2] | 20.226 [S5] | 71.0% [A13_2] |
| Licensing (U.S.) | 6.623 [A2_5] | 3.554 [A2_6] | −46.3% [C2_3] | 3.492 [A5_3] | 1.149 [S3] | 4.641 [C6_3] | 4.513 [S6] | 95.1% [C7] |
| **Revenue** | **33.363 [A1]** | **50.451 [A1_2]** | +51.2% [C2_4] | **37.272 [A6]** | **12.281 [C4]** | **49.553 [E1]** | **52.327 [E1_2]** | |
| Gross margin | 72.2% [C8] | 80.1% [C8_2] | | 81.4% [C8_3] | | 81.4% [C9] | 81.0% [C9_2] | |
| **Adj. EBITDA** | **15.684 [A3]** | **28.057 [A3_2]** | +78.9% [C2_5] | **21.789 [A6_2]** | **6.870 [C10]** | **28.659 [C10_2]** | **29.523 [S7]** | |
| Adj. EBITDA margin | 47.0% [C11] | 55.6% [C11] | | 58.5% [C11] | | **57.8% [C11]** | **56.4% [C11_2]** | |

FY26E base growth: revenue −1.8%, adjusted EBITDA +2.1%. FY27E: revenue +5.6%, adjusted EBITDA +3.0% [C12].

## Totals (step 2a)

- **No guidance.** No numeric outlook for 2026 or 2027 [G1]. No `C`. Top-down and calibrated top-down are absent.
- **Revenue base = Consensus [E1]** (Yahoo via yfinance, pulled 19 December 2026, after the Q3 release; 4 analysts): FY26 CAD 71.485M (69.882–72.638), FY27 CAD 75.487M (71.551–79.489). Converted at **1.4426 CAD/USD [C1]**, the Bank of Canada rate on 18 December 2026 [E3]: FY26 **49.553**, FY27 **52.327** [C3]. The prior case converted at Yahoo's FY25 implied rate 1.3622; at that rate FY26 would be 52.477 and FY27 55.416 [C3]. Spot is used because the estimates are current CAD figures and the CAD has weakened since FY25.
- **EBITDA:** no guidance and no EBITDA consensus. With a revenue Consensus but no EBITDA Consensus, EBITDA is the cost build on the Consensus revenue (2e) [C10][S7]. Flagged.

| View | FY26E revenue | FY27E revenue | FY26E adj. EBITDA | FY27E adj. EBITDA |
|---|---:|---:|---:|---:|
| Bottom-up | 49.718 [C15] | 51.287 [C15_2] | 28.659 [C16] | 29.523 [C16_2] |
| Top-down | absent: No revenue or EBITDA guidance range; Cipher gives no numeric outlook (G1). | absent: No revenue or EBITDA guidance range; Cipher gives no numeric outlook (G1). | absent: No revenue or EBITDA guidance range; Cipher gives no numeric outlook (G1). | absent: No revenue or EBITDA guidance range; Cipher gives no numeric outlook (G1). |
| Calibrated top-down | absent: No guidance range, so no C. | absent: No guidance range, so no C. | absent: No guidance range, so no C. | absent: No guidance range, so no C. |
| Consensus | 49.553 [E1] | 52.327 [E1_2] | absent: Yahoo publishes revenue and EPS estimates only; no EBITDA consensus. | absent: Yahoo publishes revenue and EPS estimates only; no EBITDA consensus. |
| **Base used** | **Consensus** | **Consensus** | **Bottom-up (cost build on Consensus revenue)** | **Bottom-up (cost build on Consensus revenue)** |
| Bottom-up / base | 1.003 [C17] | 0.980 [C17_3] | 1.000 [C17_2] | 1.000 [C17_2] |
| Consensus / base | 1.000 [C17_2] | 1.000 [C17_2] | absent: No EBITDA consensus. | absent: No EBITDA consensus. |
| Bottom-up / Consensus | 1.003 [C17] | 0.980 [C17_3] | absent: No EBITDA consensus. | absent: No EBITDA consensus. |

Bottom-up revenue is the unscaled line build [C15]. The unscaled-revenue EBITDA cost build is 28.793 (FY26E) and 28.681 (FY27E) [C16].

## Lines, then the scale (2b–2d)

| Line | Pattern | Unscaled Q4 2026E | Unscaled FY26E | Unscaled FY27E |
|---|---|---:|---:|---:|
| Natroba | Mature/declining; commercial channels offsetting | Q4 2025 7.446 × (1 − 9.8%) = 6.713 [S1] | 27.039 | × 1.00 = 27.039 [S4] |
| Canadian portfolio | Ramping (public coverage) | Q4 2025 4.191 × 1.09 = 4.568 [S2] | 18.022 | × 1.10 = 19.824 [S5] |
| Licensing | Mature/declining | 9M 2026 average 3.492 / 3 = 1.164 [S3] | 4.656 | × 0.95 = 4.423 [S6] |
| **Total** | | **12.446** | **49.718** | **51.287** |

- **Q4 2026E scale = 0.9867 [C14]; FY27E scale = 1.0203 [C14].** Both within 10% of 1, unlike the prior case (1.11 and 1.16). Bear scales 0.897 / 0.967; bull 1.051 / 1.074 [C14].
- **Run rate (2d):** the Natroba decline is treated as recurring (Medicaid covered lives, A25). The Q3 sequential +14% includes a Walmart stocking program that management declined to quantify [G7], so it is not extrapolated. Arbitration income and recoveries (4.453 nine-month) are excluded from adjusted EBITDA by the company [A24] and are not in the run rate. Acquisition costs of 0.271 nine-month are M&A costs treated as one-time [A24].

## Costs (2e)

- **Gross margin:** line margins held at nine-month 2026: Natroba 86%, Canada 71% [A13]; licensing residual 95.1% [C7]. Total margin moves with mix: FY25 80.1%, 9M 2026 81.4% [C8].
- **Cash operating cost** = Q3 2026 gross profit 10.357 − Q3 adjusted EBITDA 7.237 = **3.120 per quarter [C5]**. Check: SG&A 1.172 + legal-cost recovery 2.172 − SBC 0.230 − acquisition costs 0.012 + R&D 0.018 = 3.120 [A12]. Q3 is above the Q1–Q2 average (about 2.72) because selling and marketing rose for Natroba awareness and Epuris coverage [A12].
- Q4E EBITDA = Q4E gross profit − 3.120 [C10]. FY27E = FY27E gross profit − 4 × 3.120 × 1.03 [S7]. No launch cost is added for Natroba Canada; management plans to use the existing Canadian infrastructure [G5].

## Scenarios

Levers [S14]: revenue at the Consensus low / mean / high [E1]; bear line gross margins (Natroba 84%, Canada 70%) [S11]; FY27 cash-opex inflation 8% / 3% / 0% [S7].

### Bear

| Line | FY24A | FY25A | YoY | 9M 2026A | Q4 2026E | FY26E | FY27E | GM used (Q4, FY27) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Natroba (U.S. product) | 11.950 [A2] | 29.990 [A2_2] | +151.0% [C2] | 20.326 [A5] | 6.025 [S1_2] | 26.351 [C6_4] | 26.149 [S4_2] | 84.0% [S11] |
| Canadian product portfolio | 14.790 [A2_3] | 16.907 [A2_4] | +14.3% [C2_2] | 13.454 [A5_2] | 4.100 [S2_2] | 17.554 [C6_5] | 19.172 [S5_2] | 70.0% [S11_2] |
| Licensing (U.S.) | 6.623 [A2_5] | 3.554 [A2_6] | −46.3% [C2_3] | 3.492 [A5_3] | 1.045 [S3_2] | 4.537 [C6_6] | 4.278 [S6_2] | 95.1% [C7] |
| **Revenue** | **33.363 [A1]** | **50.451 [A1_2]** | +51.2% [C2_4] | **37.272 [A6]** | **11.170 [C4_2]** | **48.442 [E1_3]** | **49.598 [E1_4]** | |
| Gross margin | 72.2% [C8] | 80.1% [C8_2] | | 81.4% [C8_3] | | 81.1% [C9_3] | 79.5% [C9_4] | |
| **Adj. EBITDA** | **15.684 [A3]** | **28.057 [A3_2]** | +78.9% [C2_5] | **21.789 [A6_2]** | **5.804 [C10_3]** | **27.593 [C10_4]** | **25.974 [S7_2]** | |
| Adj. EBITDA margin | 47.0% [C11] | 55.6% [C11] | | 58.5% [C11] | | **57.0% [C11_3]** | **52.4% [C11_4]** | |

### Bull

| Line | FY24A | FY25A | YoY | 9M 2026A | Q4 2026E | FY26E | FY27E | GM used (Q4, FY27) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Natroba (U.S. product) | 11.950 [A2] | 29.990 [A2_2] | +151.0% [C2] | 20.326 [A5] | 7.056 [S1_3] | 27.382 [C6_7] | 29.050 [S4_3] | 86.0% [A13] |
| Canadian product portfolio | 14.790 [A2_3] | 16.907 [A2_4] | +14.3% [C2_2] | 13.454 [A5_2] | 4.801 [S2_3] | 18.255 [C6_8] | 21.299 [S5_3] | 71.0% [A13_2] |
| Licensing (U.S.) | 6.623 [A2_5] | 3.554 [A2_6] | −46.3% [C2_3] | 3.492 [A5_3] | 1.223 [S3_3] | 4.715 [C6_9] | 4.752 [S6_3] | 95.1% [C7] |
| **Revenue** | **33.363 [A1]** | **50.451 [A1_2]** | +51.2% [C2_4] | **37.272 [A6]** | **13.080 [C4_3]** | **50.352 [E1_5]** | **55.101 [E1_6]** | |
| Gross margin | 72.2% [C8] | 80.1% [C8_2] | | 81.4% [C8_3] | | 81.4% [C9_5] | 81.0% [C9_2] | |
| **Adj. EBITDA** | **15.684 [A3]** | **28.057 [A3_2]** | +78.9% [C2_5] | **21.789 [A6_2]** | **7.520 [C10_5]** | **29.309 [C10_6]** | **32.144 [S7_3]** | |
| Adj. EBITDA margin | 47.0% [C11] | 55.6% [C11] | | 58.5% [C11] | | **58.2% [C11_5]** | **58.3% [C11_6]** | |

## Operating-path leaves (written to forecast.json; sent in valuation_request_v02.json)

| Leaf | Base | Bear | Bull |
|---|---|---|---|
| `sales_growth FY26E, FY27E` | -0.0178, +0.0560 [C12] | -0.0398, +0.0239 [C12_3] | -0.0020, +0.0943 [C12_5] |
| `ebitda_growth FY26E, FY27E` | +0.0214, +0.0302 [C12_2] | -0.0165, -0.0587 [C12_4] | +0.0446, +0.0967 [C12_6] |
| `me` | 0.5642 [C13] | 0.5237 [C13_2] | 0.5834 [C13_3] |
| `mc` | 0.6870 [S8] | 0.6596 [S8_2] | 0.6966 [S8_3] |
| `gsnext` | 0.0189 [S9] | 0.0189 [S9] | 0.0189 [S9] |
| `ebitda_basis` | organic [S10] | organic [S10] | organic [S10] |
| acquisition status | none [G6] | none [G6] | none [G6] |

`gsnext` is the FY2028E line build (53.315 base) over FY27E revenue, minus 1 [S9]. It is below the prior case's 5% because FY27E Consensus growth is now +5.6% and Natroba is held flat.

## Year-0 balance sheet and valuation inputs (documented; Finagle supplies them unless stated)

| Item | FY2025A (year 0) | Later | Tag |
|---|---:|---:|---|
| Cash | 7.493 [A16] | 15.327 at 30 Sep 2026; about 20.0 after the October award receipt [A17][A22] | [A] |
| Long-term debt | 5.000 [A16] | nil since 30 March 2026 [A23] | [A] |
| Lease obligations | 0.505 [A16] | 0.644 at 30 Sep 2026 [A17] | [A] |
| Shares (M) | 25.281 [A18] | 25.231 at 30 Sep 2026 [A18] | [A] |
| Non-capital losses | 135.637 [A19] | not updated in Q3 | [A] |
| D&A | 7.232 = intangibles amortization 6.9 + depreciation 0.3 [A14] | 9M 2026 5.387 = 5.2 + 0.2 [A15] | [A] |
| Cash capex (PP&E + intangibles) | 0.201 [A20] | 9M 2026 0.829 [A21] | [A] |

Year-0 working capital excluding cash, debt and leases = 11.206 + 8.190 + 1.158 − 6.391 − 0.007 − 0.006 − 18.349 = −4.199 [A16][C]. Year 0 stays the FY2025 audited balance sheet. There was no equity raise after year-end, only NCIB buybacks and option exercises [A21]. The October Sun award receipt and the March revolver repayment are post-year-0 events; they are not equity offerings or contingent payments owed, so they are not on the cash and share schedule. Cash already inside year 0 is not listed.

For capex method 1, only depreciation of property and equipment (0.3 in FY2025 [A14]) is the tangible/lease-type depreciation; intangible amortization (6.9) is excluded under the standing rule. Cash capex was 0.201 in FY2025 [A20]. No capex path is supplied; there is no capex guidance.

## Cash and share adjustments

- Piclidenoson development and regulatory milestones payable to Can-Fite: CDN$1.0M [A27] = −0.693 USD [C1]; probability 0.5 [S12]; date 2027-12-31 [S13]. No equity offerings found.

## Assumptions to revise

1. **Revenue = Consensus converted at spot 1.4426 (E1, C1).** At the prior 1.3622 rate, USD revenue is about 6% higher.
2. **Natroba flat in FY27E (S4)** and Q4 at the nine-month YoY rate (S1). Upside if commercial channels and Walmart convert; downside if Medicaid losses deepen.
3. **Canada +9% in Q4 (S2) and +10% in FY27E (S5)** from public coverage.
4. **Cash opex at the Q3 run rate 3.120 (C5), +3% in FY27E (S7).**
5. **gsnext 1.9% (S9)**, with Natroba Canada excluded.

Other judgments: licensing Q4 run rate (S3) and −5% FY27E (S6); `mc` (S8); bear margins (S11); milestone probability and date (S12, S13); scenario levers (S14).

## Numbered sources

- **D1** Cipher Pharmaceuticals, 2025 Annual Report (MD&A and audited consolidated financial statements), March 2026. PDF page numbers. (D1) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **D2** Cipher Pharmaceuticals, Quarterly Report Q3 2026 (MD&A and unaudited interim financial statements), filed November 2026. PDF page numbers. (D2) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **D3** Cipher Pharmaceuticals, Q3 2026 results press release, 12 November 2026 (HTML; no page numbers). (D3) https://www.cipherpharma.com/press-releases/cipher-pharmaceuticals-reports-third-quarter-2026-results/
- **D4** Cipher Pharmaceuticals Q3 2026 earnings call transcript, 13 November 2026, stockanalysis.com (Quartr). Third-party transcript (HTML; no page numbers). (D4) https://stockanalysis.com/quote/tsx/CPH/transcripts/731193-q3-2026/
- **D5** Cipher Pharmaceuticals press release, 'Cipher Receives Health Canada Approval of Natroba (Spinosad)', 10 December 2026 (HTML; no page numbers). (D5) https://www.cipherpharma.com/press-releases/cipher-receives-health-canada-approval-of-natroba-spinosad/
- **D6** Yahoo Finance analysis page for CPH.TO, revenue estimates pulled via yfinance on 19 December 2026 (HTML; no page numbers). (D6) https://finance.yahoo.com/quote/CPH.TO/analysis/
- **D7** Bank of Canada Valet API, daily USD/CAD (FXUSDCAD) observations, pulled 19 December 2026. (D7) https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=5
- **D8** Cipher Pharmaceuticals, Quarterly Report Q2 2026, filed August 2026. PDF page numbers. (D8) https://www.cipherpharma.com/wp-content/uploads/2026/08/Cipher-Quarterly-Report-Q2-2026.pdf
- **D9** Cipher Pharmaceuticals, Quarterly Report Q1 2026, filed May 2026. PDF page numbers. (D9) https://www.cipherpharma.com/wp-content/uploads/2026/05/Cipher-Quarterly-Report-Q1-2026.pdf
- **D10** Cipher Pharmaceuticals, Quarterly Report Q3 2025, filed November 2025. PDF page numbers. (D10) https://www.cipherpharma.com/wp-content/uploads/2025/11/Cipher-Quarterly-Report-Q3-2025.pdf
- **D11** Cipher Pharmaceuticals, 2024 Annual Report, March 2025. PDF page numbers. (D11) https://www.cipherpharma.com/wp-content/uploads/2025/03/Cipher-Annual-Report-2024.pdf
- **D12** FRED series T10YIE, 10-Year Breakeven Inflation Rate, CSV downloaded with curl on 19 December 2026. (D12) https://fred.stlouisfed.org/series/T10YIE
- **A1** Net revenue 50,451 / 33,363 (2025 / 2024, thousands USD). D1, p.8. (D1, p.8) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A2** Segment note 19: Canada Product revenue 16,907 / 14,790; U.S. Product revenue 29,990 / 11,950; Licensing revenue 3,554 / 6,623; Total net revenue 50,451 / 33,363 (2025 / 2024). D1, p.83. (D1, p.83) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A3** Adjusted EBITDA 28,057 / 15,684 / 12,719 (2025 / 2024 / 2023). D1, p.14. (D1, p.14) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A4** Cost of products sold 10,029 / 9,260 (2025 / 2024); gross profit = net revenue - cost of products sold. D1, p.9. (D1, p.9) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A5** Segment note, nine months ended September 30, 2026 (2025): Canada Product revenue 13,454 (12,716); U.S. Product revenue 20,326 (22,544); Licensing revenue 3,492 (2,973); Total net revenue 37,272 (38,233). D2, p.41. (D2, p.41) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A6** Key performance measures YTD 2026: Net revenue 37,272; Gross profit 30,353; Adjusted EBITDA 21,789. D2, p.5. (D2, p.5) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A7** Segment note, three months ended September 30, 2026 (2025): Canada Product revenue 4,333 (3,973); U.S. Product revenue 7,139 (8,100); Licensing revenue 1,228 (760). D2, p.41. (D2, p.41) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A8** Segment note Q1 2026 (Q1 2025): Canada Product revenue 4,493 (4,605); U.S. Product revenue 6,898 (6,679); Licensing revenue 1,114 (735). D9, segment note. (D9) https://www.cipherpharma.com/wp-content/uploads/2026/05/Cipher-Quarterly-Report-Q1-2026.pdf
- **A9** Segment note, three and six months ended June 30, 2026 (2025): Q2 Canada 4,628 (4,138); Q2 U.S. product 6,289 (7,765); Q2 licensing 1,150 (1,478). D8, p.39. (D8, p.39) https://www.cipherpharma.com/wp-content/uploads/2026/08/Cipher-Quarterly-Report-Q2-2026.pdf
- **A10** Segment note, nine months ended September 30, 2024: Canada Product revenue 10,788; U.S. Product revenue 5,480; Licensing revenue 5,273. Segment note, three months ended September 30, 2024: Canada 3,835; U.S. product 5,480; Licensing 1,055. D10 (Q3 2025 report comparative segment note). (D10) https://www.cipherpharma.com/wp-content/uploads/2025/11/Cipher-Quarterly-Report-Q3-2025.pdf
- **A11** Quarterly Adjusted EBITDA: Q3 2024 4,086; Q4 2024 4,966; Q1 2025 6,186; Q2 2025 7,586; Q3 2025 7,317; Q4 2025 6,968; Q1 2026 7,710; Q2 2026 6,842; Q3 2026 7,237 (thousands USD). D2 p.5; D10 p.5; D1 p.5. (D2, p.5) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A12** SG&A breakdown Q3 2026: Salaries and benefits 1,294; Share-based compensation 230; Acquisition, restructuring and other costs 12; Professional fees 510; Selling and marketing 940; Recovery of legal costs (2,172); Other general and administrative 358; Total 1,172. Research and development 18. D2, pp.9, 11. (D2, p.11) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A13** Gross margin on Natroba and its authorized generic Spinosad was 86% for the nine months ended September 30, 2026; Gross margin on the Company's Canadian product portfolio was 71% for the nine months ended September 30, 2026. D2, p.10. (D2, p.10) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A14** Depreciation and amortization for 2025 ... includes $6.9 million for amortization of intangible assets and $0.3 million for depreciation of property and equipment (D&A 7,232). D1, MD&A; cash flow statement D1. (D1) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A15** Depreciation and amortization for the nine months ended September 30, 2026 ... includes $5.2 million for amortization of intangible assets and $0.2 million for depreciation of property and equipment (Q3: $1.7 million and $0.1 million). D2, p.10. (D2, p.10) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A16** Balance sheet at December 31, 2025: Cash and cash equivalents 7,493; Accounts receivable 11,206; Inventory 8,190; Prepaid expenses 1,158; Accounts payable and accrued liabilities 6,391; Income taxes payable 7; Interest payable 6; Contract liabilities 18,349; Long-term debt 5,000; lease obligations 289 current + 216 non-current. D1, p.53. (D1, p.53) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A17** Balance sheet at September 30, 2026: Cash and cash equivalents 15,327; Trade and other receivables 18,453; Inventory 8,231; Prepaid 1,005; Accounts payable and accrued liabilities 6,362; Contract liabilities 14,941; Long-term debt nil; lease obligations 304 + 340; Deferred tax assets 39,292. D2, p.27. (D2, p.27) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A18** As at September 30, 2026, the Company had 25,231,012 common shares issued and outstanding, compared to 25,281,181 common shares as at December 31, 2025. D2, p.18. (D2, p.18) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A19** The Company has available total recognized and unrecognized non-capital losses of $135,637 (2024 $154,382) ... The non-capital losses expire in varying amounts from 2029 to 2040. D1, p.81 (note 17). Statutory rate 26.5%. (D1, p.81) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A20** Cash flow FY2025: Purchase of property and equipment (28); Purchase of intangible assets (173); Payment of lease obligations (306); Purchase of common shares under a common share repurchase plan (5,381). D1, cash flow statement. (D1) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A21** Cash flow nine months 2026: Purchase of property and equipment (12); Purchase of intangible assets (817); Payment of lease obligations (254); Repayment of long-term debt (5,000); Purchase of common shares (2,086). D2, p.30. (D2, p.30) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A22** In October 2026, Cipher received payment of $5.7 million in respect of the compensatory damages, attorneys' fees and expenses, and related interest ... total cash balance to approximately $20.0 million following the end of the quarter. D3. (D3) https://www.cipherpharma.com/press-releases/cipher-pharmaceuticals-reports-third-quarter-2026-results/
- **A23** As of March 30, 2026, the balance on the Company's revolving credit facility had been reduced to $nil and remains $nil as of September 30, 2026. D2, p.7. (D2, p.7) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A24** Adjusted EBITDA reconciliation, nine months 2026: Arbitration related costs and recoveries (4,453); Acquisition, restructuring and other costs 271; Share-based compensation 857. D2, p.15. (D2, p.15) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A25** Product revenue from Natroba ... decreased by $1.0 million or 12% to $7.1 million for the three months ended September 30, 2026 ... due to lower sales volumes to Medicaid covered patients in 2026 ... arising from reductions in the number of covered lives under Medicaid programs. D2, p.9. (D2, p.9) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A26** No amounts have been recognized for the 15% royalty, as the Company requires additional information to reliably estimate the royalty earned to-date. D3. (D3) https://www.cipherpharma.com/press-releases/cipher-pharmaceuticals-reports-third-quarter-2026-results/
- **G1** Business Strategy & Outlook in the Q3 2026 release lists focus areas only (Driving market share growth of Natroba; Acquiring or in-licensing complementary products; Out-licensing; Health Canada approval for Natroba). No numeric revenue or EBITDA outlook. D3; D2 searched. (D3) https://www.cipherpharma.com/press-releases/cipher-pharmaceuticals-reports-third-quarter-2026-results/
- **G2** Interim CEO: 'The commercial initiatives we put in place this year, including expanded awareness campaigns and broader retail pharmacy availability, are beginning to take effect, and we expect them to continue to gain traction as we work through the impact of lower Medicaid enrollment.' D3, 12 November 2026. (D3) https://www.cipherpharma.com/press-releases/cipher-pharmaceuticals-reports-third-quarter-2026-results/
- **G3** Interim CEO: 'we expect this expanded coverage to continue contributing to market share growth over time, particularly in key markets where a sizable portion of the patient population has drug coverage through publicly funded drug plans'; 'we expect this expanded access to support further growth of the product.' D4, 13 November 2026. (D4) https://stockanalysis.com/quote/tsx/CPH/transcripts/731193-q3-2026/
- **G4** Licensing revenue ... increase ... primarily attributable to higher product shipments on which the Company earns revenue from supplying product, partially offset by lower royalty revenue. D2, p.8. (D2, p.8) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **G5** Health Canada has issued a Notice of Compliance (NOC), approving Natroba (Spinosad) topical suspension, for the treatment of two indications: (i) head lice, and (ii) scabies. ... which we intend to leverage in making this highly effective treatment for head lice and scabies available to Canadians. D5, 10 December 2026. No launch date or dollar amount given. (D5) https://www.cipherpharma.com/press-releases/cipher-receives-health-canada-approval-of-natroba-spinosad/
- **G6** Interim CEO, Q2 2026 call: 'we ultimately determined that not continuing with the process was the right decision at this time ... the deal did not materialize.' Q3 2026 MD&A: acquisition costs related to 'an acquisition opportunity, which ultimately did not materialize.' D2, p.11. (D2, p.11) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **G7** During Q3 2026, the Company implemented a stocking program to make Natroba and/or its authorized generic Spinosad available at all Walmart pharmacy locations across the U.S. D3. President on the call declined to quantify the stocking share of Q3 sequential growth. D4. (D3) https://www.cipherpharma.com/press-releases/cipher-pharmaceuticals-reports-third-quarter-2026-results/
- **E1** Yahoo Finance revenue consensus CPH.TO, CAD, yfinance 19 December 2026: current year (FY2026) avg 71,484,600, low 69,881,790, high 72,638,070, 4 analysts; next year (FY2027) avg 75,486,970, low 71,550,660, high 79,488,860, 4 analysts; yearAgoRevenue 68,725,360. No FY2028 estimate shown. No EBITDA consensus. D6. (D6) https://finance.yahoo.com/quote/CPH.TO/analysis/
- **E2** Yahoo Finance revenue consensus used in the 29 October 2026 case, CAD: FY2026 avg 70,849,480 (70,297,000-71,263,950); FY2027 avg 81,352,800 (74,944,680-92,376,380). Converted then at 1.3622. (D6) https://finance.yahoo.com/quote/CPH.TO/analysis/
- **S1** Natroba Q4 2026E unscaled = Q4 2025 7.446 x (1 + nine-month 2026 YoY -9.8%). Why: the Medicaid covered-lives loss is structural (A25) and still drove Q3 (-12% YoY); the 14% sequential Q3 rise includes an unquantified Walmart stocking program (G7), so the nine-month rate is used rather than a rebound. Volume effect.
- **S2** Canadian portfolio Q4 2026E unscaled = Q4 2025 4.191 x (1 + 9.0%). Why: Q2 and Q3 2026 grew 11.8% and 9.1% YoY, and public listings took effect in B.C. (17 Aug), Quebec (27 Aug) and Alberta (1 Oct 2026) (G3); +9% holds about the Q3 rate into Q4. Volume effect.
- **S3** Licensing Q4 2026E unscaled = nine-month 2026 quarterly average 3.492 / 3 = 1.164. Why: 2026 licensing is running above 2025 on partner shipments that are variable period to period (G4); the 2026 run rate is the best guide for Q4.
- **S4** Natroba FY2027E unscaled = FY2026E unscaled x 1.00. Why: Medicaid pressure persists while commercial-channel initiatives gain traction (G2); a flat year balances the two. Q3 sequential improvement is not extrapolated because the Walmart stocking share is undisclosed (G7).
- **S5** Canadian portfolio FY2027E unscaled = FY2026E unscaled x 1.10. Why: first full year of public drug plan coverage in B.C., Quebec and Alberta, where management expects expanded access to support further growth and market share gains (G3). Volume effect. Keeps the prior case's +10%.
- **S6** Licensing FY2027E unscaled = FY2026E unscaled x 0.95. Why: Absorica portfolio faces a competitive landscape with reduced net selling prices (G4); shipments are lumpy. The Absorica LD Canada 15% royalty is not added: not recognized and not estimable (A26), and the consensus total would include any analyst estimate of it.
- **S7** FY2027E cash operating cost = 4 x Q3 2026 cash opex 3.120 x (1 + inflation). Base +3%, bear +8%, bull 0%. Why: Q3 cash opex is above the Q1-Q2 average because selling and marketing rose for Natroba awareness and Epuris coverage (A12); +3% is wage and price inflation on that higher run rate. No cost is added for a Natroba Canada launch; management plans to use the existing Canadian infrastructure (G5).
- **S8** mc = average of me and the FY2027E gross margin, per scenario. Judgment for the fade margin.
- **S9** gsnext (FY2028E) = FY2027E line build carried one more year on the base-case (scaled) FY2027E lines: Natroba flat (S4), Canada +6% (coverage gains mature after the first full public-listing year), licensing -5% (S6); Natroba Canada not added because no launch date or amount was given (G5). Company gsnext = FY2028E total / FY2027E revenue - 1.
- **S10** ebitda_basis = organic. No acquisition has closed; the Q2 2026 process did not materialize (G6) and no deal is in the window.
- **S11** Bear uses Q3 2025 line gross margins for Natroba and Canada (84% and 70%, prior case A9 basis) instead of nine-month 2026 86% and 71%; base and bull hold nine-month 2026 margins.
- **S12** Piclidenoson milestone probability 0.5: payable only if clinical and regulatory milestones are met; interim analysis results expected Q1 2027; no source states a probability.
- **S13** Piclidenoson milestone date 2027-12-31: the filing gives no payment date; a source that gives only a year-equivalent window (results in Q1 2027, submissions later) is placed at the FY2027 year-end.
- **S14** Bear/bull revenue totals = Yahoo consensus low/high for each year (E1), converted at C1. Scenario levers: consensus range position, line gross margins (bear), FY2027 cash-opex inflation.
- **E3** Bank of Canada daily USD/CAD rate 1.4426 on 18 December 2026 (1.4449 on 17 December). D7. (D7) https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=5
- **C1** FX = Bank of Canada USD/CAD 1.4426 on 18 December 2026 (E3). Yahoo shows the consensus in CAD; spot is used because the estimates are current CAD figures. The prior case used Yahoo's FY25 implied rate 1.3622. (D7) Inputs: E3, E1. https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=5
- **C2** YoY = current / prior - 1. (D1, p.8) Inputs: A1, A2, A3. https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **C3** Consensus in USD = CAD consensus (E1) / FX (C1). (D6) Inputs: E1, C1. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C4** Q4 2026E revenue = FY2026E consensus in USD (C3) - nine-month 2026 revenue (A6). (D6) Inputs: C3, A6. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C5** Q3 2026 cash operating cost = Q3 gross profit (12.700 - 2.343 = 10.357) - Q3 adjusted EBITDA 7.237 = 3.120. Equivalent: SG&A 1.172 + legal-cost recovery 2.172 - SBC 0.230 - acquisition costs 0.012 + R&D 0.018 = 3.120 (A12). (D2, p.11) Inputs: A12, A6. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C6** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C7** Licensing gross margin = (9M gross profit 30.353 - 20.326 x 86% - 13.454 x 71%) / 3.492 = 0.9508. Residual; uses rounded A13 margins. (D2, p.10) Inputs: A6, A5, A13. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C8** Gross margin = gross profit / net revenue. (D1, p.9) Inputs: A1, A4, A6. https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **C9** Forecast gross margin = sum of line revenue x line margin / revenue. (D2, p.10) Inputs: A13, C7. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C10** Q4E adjusted EBITDA = Q4E gross profit - Q3 cash opex (C5); FY26E = 9M adjusted EBITDA + Q4E. (D2, p.11) Inputs: C5, A6, C9. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C11** Adjusted EBITDA margin = adjusted EBITDA / revenue. (D2, p.5) Inputs: C10, C3. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C12** Growth rates from A1, A3, C3, C10. (D6) Inputs: A1, A3, C3, C10, S7. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C13** me = FY27E adjusted EBITDA / FY27E revenue. (D2, p.5) Inputs: S7, E1. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C14** Scale factors: Q4 = Q4E total (C4) / sum of unscaled Q4 lines; FY27 = FY27E consensus USD / sum of unscaled FY27 lines. (D6) Inputs: C4, S1, S2, S3, S4, S5, S6, C3. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C15** Unscaled bottom-up revenue: FY26E = 9MA + unscaled Q4 lines; FY27E = sum of unscaled FY27 lines. (D2, p.41) Inputs: A5, S1, S2, S3, S4, S5, S6. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C16** Unscaled bottom-up EBITDA = revenue x line margins - cash opex on the unscaled revenue. (D2, p.11) Inputs: C15, C5, S7, A13. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C17** Views ratios = view / base. (D6) Inputs: C15, C3, C16. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **A27** The Company has development and regulatory milestone payments of CDN$1.0 million related to its near-term pipeline product, Piclidenoson, that become payable upon achievement of certain clinical trial and regulatory approval metrics. D2, p.18. (D2, p.18) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A13_2** Gross margin on Natroba and its authorized generic Spinosad was 86% for the nine months ended September 30, 2026; Gross margin on the Company's Canadian product portfolio was 71% for the nine months ended September 30, 2026. D2, p.10. (D2, p.10) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A1_2** Net revenue 50,451 / 33,363 (2025 / 2024, thousands USD). D1, p.8. (D1, p.8) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A2_2** Segment note 19: Canada Product revenue 16,907 / 14,790; U.S. Product revenue 29,990 / 11,950; Licensing revenue 3,554 / 6,623; Total net revenue 50,451 / 33,363 (2025 / 2024). D1, p.83. (D1, p.83) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A2_3** Segment note 19: Canada Product revenue 16,907 / 14,790; U.S. Product revenue 29,990 / 11,950; Licensing revenue 3,554 / 6,623; Total net revenue 50,451 / 33,363 (2025 / 2024). D1, p.83. (D1, p.83) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A2_4** Segment note 19: Canada Product revenue 16,907 / 14,790; U.S. Product revenue 29,990 / 11,950; Licensing revenue 3,554 / 6,623; Total net revenue 50,451 / 33,363 (2025 / 2024). D1, p.83. (D1, p.83) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A2_5** Segment note 19: Canada Product revenue 16,907 / 14,790; U.S. Product revenue 29,990 / 11,950; Licensing revenue 3,554 / 6,623; Total net revenue 50,451 / 33,363 (2025 / 2024). D1, p.83. (D1, p.83) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A2_6** Segment note 19: Canada Product revenue 16,907 / 14,790; U.S. Product revenue 29,990 / 11,950; Licensing revenue 3,554 / 6,623; Total net revenue 50,451 / 33,363 (2025 / 2024). D1, p.83. (D1, p.83) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A3_2** Adjusted EBITDA 28,057 / 15,684 / 12,719 (2025 / 2024 / 2023). D1, p.14. (D1, p.14) https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **A5_2** Segment note, nine months ended September 30, 2026 (2025): Canada Product revenue 13,454 (12,716); U.S. Product revenue 20,326 (22,544); Licensing revenue 3,492 (2,973); Total net revenue 37,272 (38,233). D2, p.41. (D2, p.41) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A5_3** Segment note, nine months ended September 30, 2026 (2025): Canada Product revenue 13,454 (12,716); U.S. Product revenue 20,326 (22,544); Licensing revenue 3,492 (2,973); Total net revenue 37,272 (38,233). D2, p.41. (D2, p.41) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **A6_2** Key performance measures YTD 2026: Net revenue 37,272; Gross profit 30,353; Adjusted EBITDA 21,789. D2, p.5. (D2, p.5) https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C10_2** Q4E adjusted EBITDA = Q4E gross profit - Q3 cash opex (C5); FY26E = 9M adjusted EBITDA + Q4E. (D2, p.11) Inputs: C5, A6, C9. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C10_3** Q4E adjusted EBITDA = Q4E gross profit - Q3 cash opex (C5); FY26E = 9M adjusted EBITDA + Q4E. (D2, p.11) Inputs: C5, A6, C9. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C10_4** Q4E adjusted EBITDA = Q4E gross profit - Q3 cash opex (C5); FY26E = 9M adjusted EBITDA + Q4E. (D2, p.11) Inputs: C5, A6, C9. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C10_5** Q4E adjusted EBITDA = Q4E gross profit - Q3 cash opex (C5); FY26E = 9M adjusted EBITDA + Q4E. (D2, p.11) Inputs: C5, A6, C9. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C10_6** Q4E adjusted EBITDA = Q4E gross profit - Q3 cash opex (C5); FY26E = 9M adjusted EBITDA + Q4E. (D2, p.11) Inputs: C5, A6, C9. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C11_2** Adjusted EBITDA margin = adjusted EBITDA / revenue. (D2, p.5) Inputs: C10, C3. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C11_3** Adjusted EBITDA margin = adjusted EBITDA / revenue. (D2, p.5) Inputs: C10, C3. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C11_4** Adjusted EBITDA margin = adjusted EBITDA / revenue. (D2, p.5) Inputs: C10, C3. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C11_5** Adjusted EBITDA margin = adjusted EBITDA / revenue. (D2, p.5) Inputs: C10, C3. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C11_6** Adjusted EBITDA margin = adjusted EBITDA / revenue. (D2, p.5) Inputs: C10, C3. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C12_2** Growth rates from A1, A3, C3, C10. (D6) Inputs: A1, A3, C3, C10, S7. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C12_3** Growth rates from A1, A3, C3, C10. (D6) Inputs: A1, A3, C3, C10, S7. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C12_4** Growth rates from A1, A3, C3, C10. (D6) Inputs: A1, A3, C3, C10, S7. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C12_5** Growth rates from A1, A3, C3, C10. (D6) Inputs: A1, A3, C3, C10, S7. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C12_6** Growth rates from A1, A3, C3, C10. (D6) Inputs: A1, A3, C3, C10, S7. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C13_2** me = FY27E adjusted EBITDA / FY27E revenue. (D2, p.5) Inputs: S7, E1. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C13_3** me = FY27E adjusted EBITDA / FY27E revenue. (D2, p.5) Inputs: S7, E1. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C14_2** Scale factors: Q4 = Q4E total (C4) / sum of unscaled Q4 lines; FY27 = FY27E consensus USD / sum of unscaled FY27 lines. (D6) Inputs: C4, S1, S2, S3, S4, S5, S6, C3. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C15_2** Unscaled bottom-up revenue: FY26E = 9MA + unscaled Q4 lines; FY27E = sum of unscaled FY27 lines. (D2, p.41) Inputs: A5, S1, S2, S3, S4, S5, S6. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C16_2** Unscaled bottom-up EBITDA = revenue x line margins - cash opex on the unscaled revenue. (D2, p.11) Inputs: C15, C5, S7, A13. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C17_2** Views ratios = view / base. (D6) Inputs: C15, C3, C16. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C17_3** Views ratios = view / base. (D6) Inputs: C15, C3, C16. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C2_2** YoY = current / prior - 1. (D1, p.8) Inputs: A1, A2, A3. https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **C2_3** YoY = current / prior - 1. (D1, p.8) Inputs: A1, A2, A3. https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **C2_4** YoY = current / prior - 1. (D1, p.8) Inputs: A1, A2, A3. https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **C2_5** YoY = current / prior - 1. (D1, p.8) Inputs: A1, A2, A3. https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **C4_2** Q4 2026E revenue = FY2026E consensus in USD (C3) - nine-month 2026 revenue (A6). (D6) Inputs: C3, A6. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C4_3** Q4 2026E revenue = FY2026E consensus in USD (C3) - nine-month 2026 revenue (A6). (D6) Inputs: C3, A6. https://finance.yahoo.com/quote/CPH.TO/analysis/
- **C6_2** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C6_3** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C6_4** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C6_5** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C6_6** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C6_7** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C6_8** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C6_9** Line FY26E = 9MA (A5) + scaled Q4E. (D2, p.41) Inputs: A5. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C8_2** Gross margin = gross profit / net revenue. (D1, p.9) Inputs: A1, A4, A6. https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **C8_3** Gross margin = gross profit / net revenue. (D1, p.9) Inputs: A1, A4, A6. https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf
- **C9_2** Forecast gross margin = sum of line revenue x line margin / revenue. (D2, p.10) Inputs: A13, C7. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C9_3** Forecast gross margin = sum of line revenue x line margin / revenue. (D2, p.10) Inputs: A13, C7. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C9_4** Forecast gross margin = sum of line revenue x line margin / revenue. (D2, p.10) Inputs: A13, C7. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **C9_5** Forecast gross margin = sum of line revenue x line margin / revenue. (D2, p.10) Inputs: A13, C7. https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf
- **E1_2** Yahoo Finance revenue consensus CPH.TO, CAD, yfinance 19 December 2026: current year (FY2026) avg 71,484,600, low 69,881,790, high 72,638,070, 4 analysts; next year (FY2027) avg 75,486,970, low 71,550,660, high 79,488,860, 4 analysts; yearAgoRevenue 68,725,360. No FY2028 estimate shown. No EBITDA consensus. D6. (D6) https://finance.yahoo.com/quote/CPH.TO/analysis/
- **E1_3** Yahoo Finance revenue consensus CPH.TO, CAD, yfinance 19 December 2026: current year (FY2026) avg 71,484,600, low 69,881,790, high 72,638,070, 4 analysts; next year (FY2027) avg 75,486,970, low 71,550,660, high 79,488,860, 4 analysts; yearAgoRevenue 68,725,360. No FY2028 estimate shown. No EBITDA consensus. D6. (D6) https://finance.yahoo.com/quote/CPH.TO/analysis/
- **E1_4** Yahoo Finance revenue consensus CPH.TO, CAD, yfinance 19 December 2026: current year (FY2026) avg 71,484,600, low 69,881,790, high 72,638,070, 4 analysts; next year (FY2027) avg 75,486,970, low 71,550,660, high 79,488,860, 4 analysts; yearAgoRevenue 68,725,360. No FY2028 estimate shown. No EBITDA consensus. D6. (D6) https://finance.yahoo.com/quote/CPH.TO/analysis/
- **E1_5** Yahoo Finance revenue consensus CPH.TO, CAD, yfinance 19 December 2026: current year (FY2026) avg 71,484,600, low 69,881,790, high 72,638,070, 4 analysts; next year (FY2027) avg 75,486,970, low 71,550,660, high 79,488,860, 4 analysts; yearAgoRevenue 68,725,360. No FY2028 estimate shown. No EBITDA consensus. D6. (D6) https://finance.yahoo.com/quote/CPH.TO/analysis/
- **E1_6** Yahoo Finance revenue consensus CPH.TO, CAD, yfinance 19 December 2026: current year (FY2026) avg 71,484,600, low 69,881,790, high 72,638,070, 4 analysts; next year (FY2027) avg 75,486,970, low 71,550,660, high 79,488,860, 4 analysts; yearAgoRevenue 68,725,360. No FY2028 estimate shown. No EBITDA consensus. D6. (D6) https://finance.yahoo.com/quote/CPH.TO/analysis/
- **S11_2** Bear uses Q3 2025 line gross margins for Natroba and Canada (84% and 70%, prior case A9 basis) instead of nine-month 2026 86% and 71%; base and bull hold nine-month 2026 margins.
- **S1_2** Natroba Q4 2026E unscaled = Q4 2025 7.446 x (1 + nine-month 2026 YoY -9.8%). Why: the Medicaid covered-lives loss is structural (A25) and still drove Q3 (-12% YoY); the 14% sequential Q3 rise includes an unquantified Walmart stocking program (G7), so the nine-month rate is used rather than a rebound. Volume effect.
- **S1_3** Natroba Q4 2026E unscaled = Q4 2025 7.446 x (1 + nine-month 2026 YoY -9.8%). Why: the Medicaid covered-lives loss is structural (A25) and still drove Q3 (-12% YoY); the 14% sequential Q3 rise includes an unquantified Walmart stocking program (G7), so the nine-month rate is used rather than a rebound. Volume effect.
- **S2_2** Canadian portfolio Q4 2026E unscaled = Q4 2025 4.191 x (1 + 9.0%). Why: Q2 and Q3 2026 grew 11.8% and 9.1% YoY, and public listings took effect in B.C. (17 Aug), Quebec (27 Aug) and Alberta (1 Oct 2026) (G3); +9% holds about the Q3 rate into Q4. Volume effect.
- **S2_3** Canadian portfolio Q4 2026E unscaled = Q4 2025 4.191 x (1 + 9.0%). Why: Q2 and Q3 2026 grew 11.8% and 9.1% YoY, and public listings took effect in B.C. (17 Aug), Quebec (27 Aug) and Alberta (1 Oct 2026) (G3); +9% holds about the Q3 rate into Q4. Volume effect.
- **S3_2** Licensing Q4 2026E unscaled = nine-month 2026 quarterly average 3.492 / 3 = 1.164. Why: 2026 licensing is running above 2025 on partner shipments that are variable period to period (G4); the 2026 run rate is the best guide for Q4.
- **S3_3** Licensing Q4 2026E unscaled = nine-month 2026 quarterly average 3.492 / 3 = 1.164. Why: 2026 licensing is running above 2025 on partner shipments that are variable period to period (G4); the 2026 run rate is the best guide for Q4.
- **S4_2** Natroba FY2027E unscaled = FY2026E unscaled x 1.00. Why: Medicaid pressure persists while commercial-channel initiatives gain traction (G2); a flat year balances the two. Q3 sequential improvement is not extrapolated because the Walmart stocking share is undisclosed (G7).
- **S4_3** Natroba FY2027E unscaled = FY2026E unscaled x 1.00. Why: Medicaid pressure persists while commercial-channel initiatives gain traction (G2); a flat year balances the two. Q3 sequential improvement is not extrapolated because the Walmart stocking share is undisclosed (G7).
- **S5_2** Canadian portfolio FY2027E unscaled = FY2026E unscaled x 1.10. Why: first full year of public drug plan coverage in B.C., Quebec and Alberta, where management expects expanded access to support further growth and market share gains (G3). Volume effect. Keeps the prior case's +10%.
- **S5_3** Canadian portfolio FY2027E unscaled = FY2026E unscaled x 1.10. Why: first full year of public drug plan coverage in B.C., Quebec and Alberta, where management expects expanded access to support further growth and market share gains (G3). Volume effect. Keeps the prior case's +10%.
- **S6_2** Licensing FY2027E unscaled = FY2026E unscaled x 0.95. Why: Absorica portfolio faces a competitive landscape with reduced net selling prices (G4); shipments are lumpy. The Absorica LD Canada 15% royalty is not added: not recognized and not estimable (A26), and the consensus total would include any analyst estimate of it.
- **S6_3** Licensing FY2027E unscaled = FY2026E unscaled x 0.95. Why: Absorica portfolio faces a competitive landscape with reduced net selling prices (G4); shipments are lumpy. The Absorica LD Canada 15% royalty is not added: not recognized and not estimable (A26), and the consensus total would include any analyst estimate of it.
- **S7_2** FY2027E cash operating cost = 4 x Q3 2026 cash opex 3.120 x (1 + inflation). Base +3%, bear +8%, bull 0%. Why: Q3 cash opex is above the Q1-Q2 average because selling and marketing rose for Natroba awareness and Epuris coverage (A12); +3% is wage and price inflation on that higher run rate. No cost is added for a Natroba Canada launch; management plans to use the existing Canadian infrastructure (G5).
- **S7_3** FY2027E cash operating cost = 4 x Q3 2026 cash opex 3.120 x (1 + inflation). Base +3%, bear +8%, bull 0%. Why: Q3 cash opex is above the Q1-Q2 average because selling and marketing rose for Natroba awareness and Epuris coverage (A12); +3% is wage and price inflation on that higher run rate. No cost is added for a Natroba Canada launch; management plans to use the existing Canadian infrastructure (G5).
- **S8_2** mc = average of me and the FY2027E gross margin, per scenario. Judgment for the fade margin.
- **S8_3** mc = average of me and the FY2027E gross margin, per scenario. Judgment for the fade margin.
- **S9_2** gsnext (FY2028E) = FY2027E line build carried one more year on the base-case (scaled) FY2027E lines: Natroba flat (S4), Canada +6% (coverage gains mature after the first full public-listing year), licensing -5% (S6); Natroba Canada not added because no launch date or amount was given (G5). Company gsnext = FY2028E total / FY2027E revenue - 1.
