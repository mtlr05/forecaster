"""Cipher Pharmaceuticals (TSX: CPH) refreshed forecast, 19 December 2026. USD millions.
Builds forecast.json. Every fact carries a tag and a numbered source id (A1, G1, E1, S1, C1, P1, D1...)
that resolves in the sources list. Run: python3 build_forecast.py"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "forecast.json"

U = {
 "D1": "https://www.cipherpharma.com/wp-content/uploads/2026/03/Cipher-Annual-Report-2025.pdf",
 "D2": "https://www.cipherpharma.com/wp-content/uploads/2026/11/Cipher-Quarterly-Report-Q3-2026.pdf",
 "D3": "https://www.cipherpharma.com/press-releases/cipher-pharmaceuticals-reports-third-quarter-2026-results/",
 "D4": "https://stockanalysis.com/quote/tsx/CPH/transcripts/731193-q3-2026/",
 "D5": "https://www.cipherpharma.com/press-releases/cipher-receives-health-canada-approval-of-natroba-spinosad/",
 "D6": "https://finance.yahoo.com/quote/CPH.TO/analysis/",
 "D7": "https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?recent=5",
 "D8": "https://www.cipherpharma.com/wp-content/uploads/2026/08/Cipher-Quarterly-Report-Q2-2026.pdf",
 "D9": "https://www.cipherpharma.com/wp-content/uploads/2026/05/Cipher-Quarterly-Report-Q1-2026.pdf",
 "D10": "https://www.cipherpharma.com/wp-content/uploads/2025/11/Cipher-Quarterly-Report-Q3-2025.pdf",
 "D11": "https://www.cipherpharma.com/wp-content/uploads/2025/03/Cipher-Annual-Report-2024.pdf",
 "D12": "https://fred.stlouisfed.org/series/T10YIE",
}
SRC = []
def src(id_, text, doc=None, page=None, inputs=None, url=None):
    e = {"id": id_, "text": text}
    if doc: e["document"] = doc
    if url or doc: e["url"] = url or U[doc]
    if page is not None: e["page"] = page
    if inputs: e["inputs"] = inputs
    SRC.append(e)
    return id_

def F(value, tag, id_, text, doc=None, page=None, url=None, nd=6):
    c = {"id": id_, "text": text}
    if url or doc: c["url"] = url or U[doc]
    if page is not None: c["page"] = page
    else: c["page_status"] = "unverified"
    v = round(value, nd) if isinstance(value, float) else value
    return {"value": v, "tag": tag, "citation": c}

# ---------------- documents ----------------
src("D1", "Cipher Pharmaceuticals, 2025 Annual Report (MD&A and audited consolidated financial statements), March 2026. PDF page numbers.", "D1")
src("D2", "Cipher Pharmaceuticals, Quarterly Report Q3 2026 (MD&A and unaudited interim financial statements), filed November 2026. PDF page numbers.", "D2")
src("D3", "Cipher Pharmaceuticals, Q3 2026 results press release, 12 November 2026 (HTML; no page numbers).", "D3")
src("D4", "Cipher Pharmaceuticals Q3 2026 earnings call transcript, 13 November 2026, stockanalysis.com (Quartr). Third-party transcript (HTML; no page numbers).", "D4")
src("D5", "Cipher Pharmaceuticals press release, 'Cipher Receives Health Canada Approval of Natroba (Spinosad)', 10 December 2026 (HTML; no page numbers).", "D5")
src("D6", "Yahoo Finance analysis page for CPH.TO, revenue estimates pulled via yfinance on 19 December 2026 (HTML; no page numbers).", "D6")
src("D7", "Bank of Canada Valet API, daily USD/CAD (FXUSDCAD) observations, pulled 19 December 2026.", "D7")
src("D8", "Cipher Pharmaceuticals, Quarterly Report Q2 2026, filed August 2026. PDF page numbers.", "D8")
src("D9", "Cipher Pharmaceuticals, Quarterly Report Q1 2026, filed May 2026. PDF page numbers.", "D9")
src("D10", "Cipher Pharmaceuticals, Quarterly Report Q3 2025, filed November 2025. PDF page numbers.", "D10")
src("D11", "Cipher Pharmaceuticals, 2024 Annual Report, March 2025. PDF page numbers.", "D11")
src("D12", "FRED series T10YIE, 10-Year Breakeven Inflation Rate, CSV downloaded with curl on 19 December 2026.", "D12")

# ---------------- actuals ----------------
LINES = ["Natroba (U.S. product)", "Canadian product portfolio", "Licensing (U.S.)"]
FY24 = dict(zip(LINES, [11.950, 14.790, 6.623]))
FY25 = dict(zip(LINES, [29.990, 16.907, 3.554]))
Q = {  # quarterly line revenue
 "Q3FY24A": dict(zip(LINES, [5.480, 3.835, 1.055])),
 "Q4FY24A": dict(zip(LINES, [11.950 - 5.480, 14.790 - 10.788, 6.623 - 5.273])),
 "Q1FY25A": dict(zip(LINES, [6.679, 4.605, 0.735])),
 "Q2FY25A": dict(zip(LINES, [7.765, 4.138, 1.478])),
 "Q3FY25A": dict(zip(LINES, [8.100, 3.973, 0.760])),
 "Q1FY26A": dict(zip(LINES, [6.898, 4.493, 1.114])),
 "Q2FY26A": dict(zip(LINES, [6.289, 4.628, 1.150])),
 "Q3FY26A": dict(zip(LINES, [7.139, 4.333, 1.228])),
}
M9 = dict(zip(LINES, [20.326, 13.454, 3.492]))
M9_25 = dict(zip(LINES, [22.544, 12.716, 2.973]))
Q4_25 = {k: FY25[k] - M9_25[k] for k in LINES}
assert abs(sum(Q4_25.values()) - 12.218) < 1e-9
for k in LINES:
    assert abs(Q["Q1FY26A"][k] + Q["Q2FY26A"][k] + Q["Q3FY26A"][k] - M9[k]) < 1e-9

REV = {"FY24A": 33.363, "FY25A": 50.451, "9MA": 37.272}
EBITDA = {"FY24A": 15.684, "FY25A": 28.057, "9MA": 21.789}
GP9 = 30.353
QEBITDA = {"Q3FY24A": 4.086, "Q4FY24A": 4.966, "Q1FY25A": 6.186, "Q2FY25A": 7.586, "Q3FY25A": 7.317,
           "Q4FY25A": 6.968, "Q1FY26A": 7.710, "Q2FY26A": 6.842, "Q3FY26A": 7.237}

src("A1", "Net revenue 50,451 / 33,363 (2025 / 2024, thousands USD). D1, p.8.", "D1", 8)
src("A2", "Segment note 19: Canada Product revenue 16,907 / 14,790; U.S. Product revenue 29,990 / 11,950; Licensing revenue 3,554 / 6,623; Total net revenue 50,451 / 33,363 (2025 / 2024). D1, p.83.", "D1", 83)
src("A3", "Adjusted EBITDA 28,057 / 15,684 / 12,719 (2025 / 2024 / 2023). D1, p.14.", "D1", 14)
src("A4", "Cost of products sold 10,029 / 9,260 (2025 / 2024); gross profit = net revenue - cost of products sold. D1, p.9.", "D1", 9)
src("A5", "Segment note, nine months ended September 30, 2026 (2025): Canada Product revenue 13,454 (12,716); U.S. Product revenue 20,326 (22,544); Licensing revenue 3,492 (2,973); Total net revenue 37,272 (38,233). D2, p.41.", "D2", 41)
src("A6", "Key performance measures YTD 2026: Net revenue 37,272; Gross profit 30,353; Adjusted EBITDA 21,789. D2, p.5.", "D2", 5)
src("A7", "Segment note, three months ended September 30, 2026 (2025): Canada Product revenue 4,333 (3,973); U.S. Product revenue 7,139 (8,100); Licensing revenue 1,228 (760). D2, p.41.", "D2", 41)
src("A8", "Segment note Q1 2026 (Q1 2025): Canada Product revenue 4,493 (4,605); U.S. Product revenue 6,898 (6,679); Licensing revenue 1,114 (735). D9, segment note.", "D9")
src("A9", "Segment note, three and six months ended June 30, 2026 (2025): Q2 Canada 4,628 (4,138); Q2 U.S. product 6,289 (7,765); Q2 licensing 1,150 (1,478). D8, p.39.", "D8", 39)
src("A10", "Segment note, nine months ended September 30, 2024: Canada Product revenue 10,788; U.S. Product revenue 5,480; Licensing revenue 5,273. Segment note, three months ended September 30, 2024: Canada 3,835; U.S. product 5,480; Licensing 1,055. D10 (Q3 2025 report comparative segment note).", "D10")
src("A11", "Quarterly Adjusted EBITDA: Q3 2024 4,086; Q4 2024 4,966; Q1 2025 6,186; Q2 2025 7,586; Q3 2025 7,317; Q4 2025 6,968; Q1 2026 7,710; Q2 2026 6,842; Q3 2026 7,237 (thousands USD). D2 p.5; D10 p.5; D1 p.5.", "D2", 5)
src("A12", "SG&A breakdown Q3 2026: Salaries and benefits 1,294; Share-based compensation 230; Acquisition, restructuring and other costs 12; Professional fees 510; Selling and marketing 940; Recovery of legal costs (2,172); Other general and administrative 358; Total 1,172. Research and development 18. D2, pp.9, 11.", "D2", 11)
src("A13", "Gross margin on Natroba and its authorized generic Spinosad was 86% for the nine months ended September 30, 2026; Gross margin on the Company's Canadian product portfolio was 71% for the nine months ended September 30, 2026. D2, p.10.", "D2", 10)
src("A14", "Depreciation and amortization for 2025 ... includes $6.9 million for amortization of intangible assets and $0.3 million for depreciation of property and equipment (D&A 7,232). D1, MD&A; cash flow statement D1.", "D1")
src("A15", "Depreciation and amortization for the nine months ended September 30, 2026 ... includes $5.2 million for amortization of intangible assets and $0.2 million for depreciation of property and equipment (Q3: $1.7 million and $0.1 million). D2, p.10.", "D2", 10)
src("A16", "Balance sheet at December 31, 2025: Cash and cash equivalents 7,493; Accounts receivable 11,206; Inventory 8,190; Prepaid expenses 1,158; Accounts payable and accrued liabilities 6,391; Income taxes payable 7; Interest payable 6; Contract liabilities 18,349; Long-term debt 5,000; lease obligations 289 current + 216 non-current. D1, p.53.", "D1", 53)
src("A17", "Balance sheet at September 30, 2026: Cash and cash equivalents 15,327; Trade and other receivables 18,453; Inventory 8,231; Prepaid 1,005; Accounts payable and accrued liabilities 6,362; Contract liabilities 14,941; Long-term debt nil; lease obligations 304 + 340; Deferred tax assets 39,292. D2, p.27.", "D2", 27)
src("A18", "As at September 30, 2026, the Company had 25,231,012 common shares issued and outstanding, compared to 25,281,181 common shares as at December 31, 2025. D2, p.18.", "D2", 18)
src("A19", "The Company has available total recognized and unrecognized non-capital losses of $135,637 (2024 $154,382) ... The non-capital losses expire in varying amounts from 2029 to 2040. D1, p.81 (note 17). Statutory rate 26.5%.", "D1", 81)
src("A20", "Cash flow FY2025: Purchase of property and equipment (28); Purchase of intangible assets (173); Payment of lease obligations (306); Purchase of common shares under a common share repurchase plan (5,381). D1, cash flow statement.", "D1")
src("A21", "Cash flow nine months 2026: Purchase of property and equipment (12); Purchase of intangible assets (817); Payment of lease obligations (254); Repayment of long-term debt (5,000); Purchase of common shares (2,086). D2, p.30.", "D2", 30)
src("A22", "In October 2026, Cipher received payment of $5.7 million in respect of the compensatory damages, attorneys' fees and expenses, and related interest ... total cash balance to approximately $20.0 million following the end of the quarter. D3.", "D3")
src("A23", "As of March 30, 2026, the balance on the Company's revolving credit facility had been reduced to $nil and remains $nil as of September 30, 2026. D2, p.7.", "D2", 7)
src("A24", "Adjusted EBITDA reconciliation, nine months 2026: Arbitration related costs and recoveries (4,453); Acquisition, restructuring and other costs 271; Share-based compensation 857. D2, p.15.", "D2", 15)
src("A25", "Product revenue from Natroba ... decreased by $1.0 million or 12% to $7.1 million for the three months ended September 30, 2026 ... due to lower sales volumes to Medicaid covered patients in 2026 ... arising from reductions in the number of covered lives under Medicaid programs. D2, p.9.", "D2", 9)
src("A26", "No amounts have been recognized for the 15% royalty, as the Company requires additional information to reliably estimate the royalty earned to-date. D3.", "D3")

# ---------------- guidance / management ----------------
src("G1", "Business Strategy & Outlook in the Q3 2026 release lists focus areas only (Driving market share growth of Natroba; Acquiring or in-licensing complementary products; Out-licensing; Health Canada approval for Natroba). No numeric revenue or EBITDA outlook. D3; D2 searched.", "D3")
src("G2", "Interim CEO: 'The commercial initiatives we put in place this year, including expanded awareness campaigns and broader retail pharmacy availability, are beginning to take effect, and we expect them to continue to gain traction as we work through the impact of lower Medicaid enrollment.' D3, 12 November 2026.", "D3")
src("G3", "Interim CEO: 'we expect this expanded coverage to continue contributing to market share growth over time, particularly in key markets where a sizable portion of the patient population has drug coverage through publicly funded drug plans'; 'we expect this expanded access to support further growth of the product.' D4, 13 November 2026.", "D4")
src("G4", "Licensing revenue ... increase ... primarily attributable to higher product shipments on which the Company earns revenue from supplying product, partially offset by lower royalty revenue. D2, p.8.", "D2", 8)
src("G5", "Health Canada has issued a Notice of Compliance (NOC), approving Natroba (Spinosad) topical suspension, for the treatment of two indications: (i) head lice, and (ii) scabies. ... which we intend to leverage in making this highly effective treatment for head lice and scabies available to Canadians. D5, 10 December 2026. No launch date or dollar amount given.", "D5")
src("G6", "Interim CEO, Q2 2026 call: 'we ultimately determined that not continuing with the process was the right decision at this time ... the deal did not materialize.' Q3 2026 MD&A: acquisition costs related to 'an acquisition opportunity, which ultimately did not materialize.' D2, p.11.", "D2", 11)
src("G7", "During Q3 2026, the Company implemented a stocking program to make Natroba and/or its authorized generic Spinosad available at all Walmart pharmacy locations across the U.S. D3. President on the call declined to quantify the stocking share of Q3 sequential growth. D4.", "D3")

# ---------------- estimates ----------------
src("E1", "Yahoo Finance revenue consensus CPH.TO, CAD, yfinance 19 December 2026: current year (FY2026) avg 71,484,600, low 69,881,790, high 72,638,070, 4 analysts; next year (FY2027) avg 75,486,970, low 71,550,660, high 79,488,860, 4 analysts; yearAgoRevenue 68,725,360. No FY2028 estimate shown. No EBITDA consensus. D6.", "D6")
src("E2", "Yahoo Finance revenue consensus used in the 29 October 2026 case, CAD: FY2026 avg 70,849,480 (70,297,000-71,263,950); FY2027 avg 81,352,800 (74,944,680-92,376,380). Converted then at 1.3622.", "D6")

# ---------------- assumptions ----------------
src("S1", "Natroba Q4 2026E unscaled = Q4 2025 7.446 x (1 + nine-month 2026 YoY -9.8%). Why: the Medicaid covered-lives loss is structural (A25) and still drove Q3 (-12% YoY); the 14% sequential Q3 rise includes an unquantified Walmart stocking program (G7), so the nine-month rate is used rather than a rebound. Volume effect.")
src("S2", "Canadian portfolio Q4 2026E unscaled = Q4 2025 4.191 x (1 + 9.0%). Why: Q2 and Q3 2026 grew 11.8% and 9.1% YoY, and public listings took effect in B.C. (17 Aug), Quebec (27 Aug) and Alberta (1 Oct 2026) (G3); +9% holds about the Q3 rate into Q4. Volume effect.")
src("S3", "Licensing Q4 2026E unscaled = nine-month 2026 quarterly average 3.492 / 3 = 1.164. Why: 2026 licensing is running above 2025 on partner shipments that are variable period to period (G4); the 2026 run rate is the best guide for Q4.")
src("S4", "Natroba FY2027E unscaled = FY2026E unscaled x 1.00. Why: Medicaid pressure persists while commercial-channel initiatives gain traction (G2); a flat year balances the two. Q3 sequential improvement is not extrapolated because the Walmart stocking share is undisclosed (G7).")
src("S5", "Canadian portfolio FY2027E unscaled = FY2026E unscaled x 1.10. Why: first full year of public drug plan coverage in B.C., Quebec and Alberta, where management expects expanded access to support further growth and market share gains (G3). Volume effect. Keeps the prior case's +10%.")
src("S6", "Licensing FY2027E unscaled = FY2026E unscaled x 0.95. Why: Absorica portfolio faces a competitive landscape with reduced net selling prices (G4); shipments are lumpy. The Absorica LD Canada 15% royalty is not added: not recognized and not estimable (A26), and the consensus total would include any analyst estimate of it.")
src("S7", "FY2027E cash operating cost = 4 x Q3 2026 cash opex 3.120 x (1 + inflation). Base +3%, bear +8%, bull 0%. Why: Q3 cash opex is above the Q1-Q2 average because selling and marketing rose for Natroba awareness and Epuris coverage (A12); +3% is wage and price inflation on that higher run rate. No cost is added for a Natroba Canada launch; management plans to use the existing Canadian infrastructure (G5).")
src("S8", "mc = average of me and the FY2027E gross margin, per scenario. Judgment for the fade margin.")
src("S9", "gsnext (FY2028E) = FY2027E line build carried one more year on the base-case (scaled) FY2027E lines: Natroba flat (S4), Canada +6% (coverage gains mature after the first full public-listing year), licensing -5% (S6); Natroba Canada not added because no launch date or amount was given (G5). Company gsnext = FY2028E total / FY2027E revenue - 1.")
src("S10", "ebitda_basis = organic. No acquisition has closed; the Q2 2026 process did not materialize (G6) and no deal is in the window.")
src("S11", "Bear uses Q3 2025 line gross margins for Natroba and Canada (84% and 70%, prior case A9 basis) instead of nine-month 2026 86% and 71%; base and bull hold nine-month 2026 margins.")
src("S12", "Piclidenoson milestone probability 0.5: payable only if clinical and regulatory milestones are met; interim analysis results expected Q1 2027; no source states a probability.")
src("S13", "Piclidenoson milestone date 2027-12-31: the filing gives no payment date; a source that gives only a year-equivalent window (results in Q1 2027, submissions later) is placed at the FY2027 year-end.")
src("S14", "Bear/bull revenue totals = Yahoo consensus low/high for each year (E1), converted at C1. Scenario levers: consensus range position, line gross margins (bear), FY2027 cash-opex inflation.")

# ---------------- FX and consensus ----------------
FX = 1.4426
src("E3", "Bank of Canada daily USD/CAD rate 1.4426 on 18 December 2026 (1.4449 on 17 December). D7.", "D7")
CONS = {"FY26E": {"avg": 71.484600, "low": 69.881790, "high": 72.638070},
        "FY27E": {"avg": 75.486970, "low": 71.550660, "high": 79.488860}}
CU = {y: {k: v / FX for k, v in d.items()} for y, d in CONS.items()}

# ---------------- build ----------------
Q4U = {LINES[0]: Q4_25[LINES[0]] * (M9[LINES[0]] / M9_25[LINES[0]]),
       LINES[1]: Q4_25[LINES[1]] * 1.09,
       LINES[2]: M9[LINES[2]] / 3}
FY26U = {k: M9[k] + Q4U[k] for k in LINES}
F27U = {LINES[0]: FY26U[LINES[0]] * 1.00, LINES[1]: FY26U[LINES[1]] * 1.10, LINES[2]: FY26U[LINES[2]] * 0.95}
GM9M = {"N": 0.86, "C": 0.71}
LIC_GM = (GP9 - M9[LINES[0]] * 0.86 - M9[LINES[1]] * 0.71) / M9[LINES[2]]
GM_BASE = {LINES[0]: 0.86, LINES[1]: 0.71, LINES[2]: LIC_GM}
GM_BEAR = {LINES[0]: 0.84, LINES[1]: 0.70, LINES[2]: LIC_GM}
Q3_GP = 12.700 - 2.343
OPEX_Q3 = Q3_GP - 7.237
E9 = EBITDA["9MA"]

def scenario(which):
    key = {"base": "avg", "bear": "low", "bull": "high"}[which]
    gm = GM_BEAR if which == "bear" else GM_BASE
    infl = {"base": 0.03, "bear": 0.08, "bull": 0.0}[which]
    t26 = CU["FY26E"][key]; t27 = CU["FY27E"][key]
    q4t = t26 - REV["9MA"]
    s4 = q4t / sum(Q4U.values())
    q4 = {k: Q4U[k] * s4 for k in LINES}
    fy26 = {k: M9[k] + q4[k] for k in LINES}
    s27 = t27 / sum(F27U.values())
    f27 = {k: F27U[k] * s27 for k in LINES}
    f28 = {LINES[0]: f27[LINES[0]], LINES[1]: f27[LINES[1]] * 1.06, LINES[2]: f27[LINES[2]] * 0.95}
    gp = lambda d: sum(d[k] * gm[k] for k in LINES)
    gp4 = gp(q4); e4 = gp4 - OPEX_Q3; e26 = E9 + e4
    gp26 = GP9 + gp4
    gp27 = gp(f27); opex27 = 4 * OPEX_Q3 * (1 + infl); e27 = gp27 - opex27
    return dict(t26=t26, t27=t27, q4t=q4t, s4=s4, s27=s27, q4=q4, fy26=fy26, f27=f27, f28=f28, gm=gm, infl=infl,
                gp4=gp4, e4=e4, e26=e26, gp26=gp26, gp27=gp27, opex27=opex27, e27=e27,
                g26=gp26 / t26, g27=gp27 / t27)

S = {w: scenario(w) for w in ("base", "bear", "bull")}
B = S["base"]

def build_lines(sc):
    out = []
    pats = {LINES[0]: "mature or declining (Medicaid volume loss; commercial channels offsetting)",
            LINES[1]: "ramping (Epuris public drug plan coverage)",
            LINES[2]: "mature or declining (Absorica competition; lumpy shipments)"}
    for k in LINES:
        p = {
          "FY24A": F(FY24[k], "A", "A2", "FY2024 line revenue, segment note 19, 2025 annual report.", "D1", 83),
          "FY25A": F(FY25[k], "A", "A2", "FY2025 line revenue, segment note 19, 2025 annual report.", "D1", 83),
          "YoY": F(FY25[k] / FY24[k] - 1, "C", "C2", "FY25A / FY24A - 1 (A2).", "D1", 83),
          "9MA": F(M9[k], "A", "A5", "Nine months ended September 30, 2026, segment note 15, Q3 2026 report.", "D2", 41),
        }
        out.append({"name": k, "pattern": pats[k], "periods": p})
    return out

def fill_forecast_periods(lines, sc, tag_suffix=""):
    q4id = {LINES[0]: "S1", LINES[1]: "S2", LINES[2]: "S3"}
    f27id = {LINES[0]: "S4", LINES[1]: "S5", LINES[2]: "S6"}
    for ln in lines:
        k = ln["name"]; p = ln["periods"]
        p["Q4E"] = F(sc["q4"][k], "S", q4id[k], "Unscaled Q4 driver (%s) x Q4 scale%s." % (q4id[k], tag_suffix), "D2", 41)
        p["FY26E"] = F(sc["fy26"][k], "C", "C6", "9MA (A5) + Q4E.", "D2", 41)
        p["FY27E"] = F(sc["f27"][k], "S", f27id[k], "Unscaled FY27 driver (%s) x FY27 scale%s." % (f27id[k], tag_suffix), "D2", 41)
        ln["gross_margin"] = F(sc["gm"][k], "A" if (sc["gm"][k] in (0.86, 0.71) ) else ("C" if k == LINES[2] else "S"),
                               "A13" if sc["gm"][k] in (0.86, 0.71) else ("C7" if k == LINES[2] else "S11"),
                               "Line gross margin used for Q4 2026E and FY2027E.", "D2", 10)
    return lines

def totals(sc, which):
    ck = {"base": "avg", "bear": "low", "bull": "high"}[which]
    t = {"revenue": {
        "FY24A": F(REV["FY24A"], "A", "A1", "Net revenue 2024.", "D1", 8),
        "FY25A": F(REV["FY25A"], "A", "A1", "Net revenue 2025.", "D1", 8),
        "YoY": F(REV["FY25A"] / REV["FY24A"] - 1, "C", "C2", "FY25A / FY24A - 1 (A1).", "D1", 8),
        "9MA": F(REV["9MA"], "A", "A6", "Net revenue nine months ended September 30, 2026.", "D2", 5),
        "Q4E": F(sc["q4t"], "C", "C4", "FY2026E consensus (USD, C3) - 9MA (A6).", "D6"),
        "FY26E": F(sc["t26"], "E", "E1", "Yahoo revenue consensus FY2026 (%s), CAD, 4 analysts, 19 December 2026, converted at C1." % ck, "D6"),
        "FY27E": F(sc["t27"], "E", "E1", "Yahoo revenue consensus FY2027 (%s), CAD, 4 analysts, 19 December 2026, converted at C1." % ck, "D6"),
    },
    "gross_margin": {
        "FY24A": F((33.363 - 9.260) / 33.363, "C", "C8", "(A1 - A4) / A1.", "D1", 9),
        "FY25A": F((50.451 - 10.029) / 50.451, "C", "C8", "(A1 - A4) / A1.", "D1", 9),
        "9MA": F(GP9 / REV["9MA"], "C", "C8", "A6 gross profit / A6 net revenue.", "D2", 5),
        "FY26E": F(sc["g26"], "C", "C9", "(9M gross profit + Q4E line gross profit) / FY26E revenue.", "D2", 10),
        "FY27E": F(sc["g27"], "C", "C9", "Sum of FY27E line revenue x line margin / FY27E revenue.", "D2", 10),
    },
    "ebitda": {
        "FY24A": F(EBITDA["FY24A"], "A", "A3", "Adjusted EBITDA 2024.", "D1", 14),
        "FY25A": F(EBITDA["FY25A"], "A", "A3", "Adjusted EBITDA 2025.", "D1", 14),
        "YoY": F(EBITDA["FY25A"] / EBITDA["FY24A"] - 1, "C", "C2", "FY25A / FY24A - 1 (A3).", "D1", 14),
        "9MA": F(E9, "A", "A6", "Adjusted EBITDA nine months ended September 30, 2026.", "D2", 5),
        "Q4E": F(sc["e4"], "C", "C10", "Q4E gross profit - Q3 2026 cash opex (C5).", "D2", 11),
        "FY26E": F(sc["e26"], "C", "C10", "9MA adjusted EBITDA (A6) + Q4E.", "D2", 5),
        "FY27E": F(sc["e27"], "S", "S7", "FY27E gross profit - 4 x Q3 cash opex x (1 + inflation).", "D2", 11),
    },
    "ebitda_margin": {
        "FY26E": F(sc["e26"] / sc["t26"], "C", "C11", "FY26E adjusted EBITDA / revenue.", "D2", 5),
        "FY27E": F(sc["e27"] / sc["t27"], "C", "C11", "FY27E adjusted EBITDA / revenue.", "D2", 5),
    }}
    return t

def finagle(sc, which):
    sg = [sc["t26"] / REV["FY25A"] - 1, sc["t27"] / sc["t26"] - 1]
    eg = [sc["e26"] / EBITDA["FY25A"] - 1, sc["e27"] / sc["e26"] - 1]
    me = sc["e27"] / sc["t27"]
    mc = (me + sc["g27"]) / 2
    gs = sum(sc["f28"].values()) / sc["t27"] - 1
    return {
      "sales_growth": F(sg, "C", "C12", "Revenue growth FY26E, FY27E off FY25A (%s)." % which, "D6"),
      "ebitda_growth": F(eg, "C", "C12", "Adjusted EBITDA growth FY26E, FY27E off FY25A (%s)." % which, "D2", 5),
      "me": F(me, "C", "C13", "FY27E adjusted EBITDA / FY27E revenue (%s)." % which, "D2", 5),
      "mc": F(mc, "S", "S8", "Average of me and FY27E gross margin (%s)." % which, "D2", 10),
      "gsnext": F(gs, "S", "S9", "FY2028E line build / FY2027E revenue - 1 (%s)." % which, "D4"),
      "ebitda_basis": F("organic", "S", "S10", "Existing business only; no acquisition in the window.", "D2", 11),
      "acquisition_disclosure": {"status": F("none", "G", "G6", "Acquisition opportunity ultimately did not materialize.", "D2", 11)},
    }, sg, eg, me, mc, gs

def organic(sc):
    return {"revenue": {"FY25A": F(REV["FY25A"], "A", "A1", "Organic = total; no deal in the window.", "D1", 8),
                        "FY26E": F(sc["t26"], "E", "E1", "Organic = total.", "D6"),
                        "FY27E": F(sc["t27"], "E", "E1", "Organic = total.", "D6")},
            "ebitda": {"FY25A": F(EBITDA["FY25A"], "A", "A3", "Organic = total.", "D1", 14),
                       "FY26E": F(sc["e26"], "C", "C10", "Organic = total.", "D2", 5),
                       "FY27E": F(sc["e27"], "S", "S7", "Organic = total.", "D2", 11)}}

# calculations sources
src("C1", "FX = Bank of Canada USD/CAD 1.4426 on 18 December 2026 (E3). Yahoo shows the consensus in CAD; spot is used because the estimates are current CAD figures. The prior case used Yahoo's FY25 implied rate 1.3622.", "D7", inputs=["E3", "E1"])
src("C2", "YoY = current / prior - 1.", "D1", 8, inputs=["A1", "A2", "A3"])
src("C3", "Consensus in USD = CAD consensus (E1) / FX (C1).", "D6", inputs=["E1", "C1"])
src("C4", "Q4 2026E revenue = FY2026E consensus in USD (C3) - nine-month 2026 revenue (A6).", "D6", inputs=["C3", "A6"])
src("C5", "Q3 2026 cash operating cost = Q3 gross profit (12.700 - 2.343 = 10.357) - Q3 adjusted EBITDA 7.237 = 3.120. Equivalent: SG&A 1.172 + legal-cost recovery 2.172 - SBC 0.230 - acquisition costs 0.012 + R&D 0.018 = 3.120 (A12).", "D2", 11, inputs=["A12", "A6"])
src("C6", "Line FY26E = 9MA (A5) + scaled Q4E.", "D2", 41, inputs=["A5"])
src("C7", "Licensing gross margin = (9M gross profit 30.353 - 20.326 x 86%% - 13.454 x 71%%) / 3.492 = %.4f. Residual; uses rounded A13 margins." % LIC_GM, "D2", 10, inputs=["A6", "A5", "A13"])
src("C8", "Gross margin = gross profit / net revenue.", "D1", 9, inputs=["A1", "A4", "A6"])
src("C9", "Forecast gross margin = sum of line revenue x line margin / revenue.", "D2", 10, inputs=["A13", "C7"])
src("C10", "Q4E adjusted EBITDA = Q4E gross profit - Q3 cash opex (C5); FY26E = 9M adjusted EBITDA + Q4E.", "D2", 11, inputs=["C5", "A6", "C9"])
src("C11", "Adjusted EBITDA margin = adjusted EBITDA / revenue.", "D2", 5, inputs=["C10", "C3"])
src("C12", "Growth rates from A1, A3, C3, C10.", "D6", inputs=["A1", "A3", "C3", "C10", "S7"])
src("C13", "me = FY27E adjusted EBITDA / FY27E revenue.", "D2", 5, inputs=["S7", "E1"])
src("C14", "Scale factors: Q4 = Q4E total (C4) / sum of unscaled Q4 lines; FY27 = FY27E consensus USD / sum of unscaled FY27 lines.", "D6", inputs=["C4", "S1", "S2", "S3", "S4", "S5", "S6", "C3"])
src("C15", "Unscaled bottom-up revenue: FY26E = 9MA + unscaled Q4 lines; FY27E = sum of unscaled FY27 lines.", "D2", 41, inputs=["A5", "S1", "S2", "S3", "S4", "S5", "S6"])
src("C16", "Unscaled bottom-up EBITDA = revenue x line margins - cash opex on the unscaled revenue.", "D2", 11, inputs=["C15", "C5", "S7", "A13"])
src("C17", "Views ratios = view / base.", "D6", inputs=["C15", "C3", "C16"])

# ---------------- views ----------------
def absent(reason): return {"absent": reason}
NOGUIDE = "No revenue or EBITDA guidance range; Cipher gives no numeric outlook (G1)."
UNSCALED_E = {}
def views():
    v = {"used": {"revenue": "consensus", "ebitda": "bottom_up"}, "revenue": {}, "ebitda": {}, "ratios": {}}
    for y, sc_key in (("FY26E", "t26"), ("FY27E", "t27")):
        bu_rev = sum(FY26U.values()) if y == "FY26E" else sum(F27U.values())
        base_rev = B[sc_key]
        v["revenue"][y] = {
          "bottom_up": F(bu_rev, "C", "C15", "Sum of unscaled lines, %s." % y, "D2", 41),
          "top_down": absent(NOGUIDE), "calibrated_top_down": absent("No guidance range, so no C."),
          "consensus": dict(F(CU[y]["avg"], "E", "E1", "Yahoo revenue consensus mean %s, CAD converted at C1." % y, "D6"),
                            analysts=4, as_of="2026-12-19")}
        # bottom-up EBITDA on unscaled revenue
        # 2e: revenue Consensus exists, no EBITDA Consensus: EBITDA = revenue base - cash cost of that revenue.
        bu_e = B["e26"] if y == "FY26E" else B["e27"]
        if y == "FY26E":
            gp4u = sum(Q4U[k] * GM_BASE[k] for k in LINES)
            unscaled_e = E9 + gp4u - OPEX_Q3
        else:
            unscaled_e = sum(F27U[k] * GM_BASE[k] for k in LINES) - 4 * OPEX_Q3 * 1.03
        UNSCALED_E[y] = unscaled_e
        base_e = B["e26"] if y == "FY26E" else B["e27"]
        v["ebitda"][y] = {
          "bottom_up": F(bu_e, "C", "C16", "Cost build on the Consensus revenue base, %s (2e: no EBITDA Consensus). Unscaled-revenue cost build: %.3f." % (y, UNSCALED_E[y]), "D2", 11),
          "top_down": absent(NOGUIDE), "calibrated_top_down": absent("No guidance range, so no C."),
          "consensus": absent("Yahoo publishes revenue and EPS estimates only; no EBITDA consensus.")}
        def ratio(num, den): return F(num / den, "C", "C17", "View / base.", "D6")
        v["ratios"][y] = {
          "revenue": {"bottom_up_over_base": ratio(bu_rev, base_rev), "top_down_over_base": absent(NOGUIDE),
                      "calibrated_top_down_over_base": absent("No guidance range."),
                      "consensus_over_base": ratio(CU[y]["avg"], base_rev),
                      "bottom_up_over_calibrated_top_down": absent("No calibrated top-down."),
                      "bottom_up_over_consensus": ratio(bu_rev, CU[y]["avg"])},
          "ebitda": {"bottom_up_over_base": ratio(bu_e, base_e), "top_down_over_base": absent(NOGUIDE),
                     "calibrated_top_down_over_base": absent("No guidance range."),
                     "consensus_over_base": absent("No EBITDA consensus."),
                     "bottom_up_over_calibrated_top_down": absent("No calibrated top-down."),
                     "bottom_up_over_consensus": absent("No EBITDA consensus.")}}
    return v

MILE_USD = 1.0 / FX
csa = {"base": [{
  "kind": "cash",
  "name": "Piclidenoson (CF-101) development and regulatory milestones payable to Can-Fite",
  "when": F("2027-12-31", "S", "S13", "No payment date given; placed at FY2027 year-end.", "D2", 18),
  "probability": F(0.5, "S", "S12", "Contingent on clinical and regulatory milestones; probability assumed.", "D2", 18),
  "amount": F(-MILE_USD, "G", "A27", "CDN$1.0 million converted at C1 = -%.3f USD." % MILE_USD, "D2", 18),
}]}
src("A27", "The Company has development and regulatory milestone payments of CDN$1.0 million related to its near-term pipeline product, Piclidenoson, that become payable upon achievement of certain clinical trial and regulatory approval metrics. D2, p.18.", "D2", 18)

payload = {
 "ticker": "CPH", "company": "Cipher Pharmaceuticals Inc. (TSX: CPH)", "units": "USD millions",
 "currency_note": "Cipher reports in USD. Yahoo consensus is shown in CAD and converted at C1 (1.4426).",
 "baseline_period": "FY25A", "explicit_periods": ["FY26E", "FY27E"], "stub_of": {"9MA": "FY26E", "Q4E": "FY26E"},
 "as_of": "2026-12-19",
}
lines = fill_forecast_periods(build_lines(B), B)
payload["lines"] = lines
payload["totals"] = totals(B, "base")
payload["organic"] = organic(B)
payload["finagle"] = finagle(B, "base")[0]
payload["views"] = views()
payload["cash_share_adjustments"] = csa
payload["bridge"] = {
 "fx_cad_per_usd": F(FX, "C", "C1", "Bank of Canada USD/CAD 18 December 2026.", "D7"),
 "q3_cash_opex": F(OPEX_Q3, "C", "C5", "Q3 2026 cash operating cost.", "D2", 11),
 "licensing_gross_margin": F(LIC_GM, "C", "C7", "Residual licensing gross margin, nine months 2026.", "D2", 10),
 "q4_scale": F(B["s4"], "C", "C14", "Base Q4 2026E scale.", "D6"),
 "fy27_scale": F(B["s27"], "C", "C14", "Base FY2027E scale.", "D6"),
 "unscaled_fy26_revenue": F(sum(FY26U.values()), "C", "C15", "Bottom-up FY26E revenue.", "D2", 41),
 "unscaled_fy27_revenue": F(sum(F27U.values()), "C", "C15", "Bottom-up FY27E revenue.", "D2", 41),
 "fy28_build_revenue": F(sum(B["f28"].values()), "S", "S9", "FY2028E line build for gsnext.", "D4"),
}
payload["scenarios"] = {}
for w in ("bear", "bull"):
    sc = S[w]
    payload["scenarios"][w] = {
      "description": "Revenue at the consensus %s; %s" % ("low" if w == "bear" else "high", "bear line margins 84%/70% and FY27 opex +8%." if w == "bear" else "base line margins and FY27 opex flat."),
      "lines": fill_forecast_periods(build_lines(sc), sc, " (%s)" % w),
      "totals": totals(sc, w), "organic": organic(sc), "finagle": finagle(sc, w)[0]}
payload["sources"] = SRC

# fix: E1 is used for several distinct values? identical id with different values fails -> give per-fact ids
def split_ids(p):
    seen = {}
    def walk(o):
        if isinstance(o, dict):
            if "value" in o and "tag" in o and isinstance(o.get("citation"), dict):
                cid = o["citation"]["id"]
                key = (o["tag"], repr(o["value"]) if not isinstance(o["value"], list) else repr(tuple(o["value"])))
                if cid not in seen:
                    seen[cid] = key
                elif seen[cid] != key:
                    n = 2
                    while "%s_%d" % (cid, n) in seen and seen["%s_%d" % (cid, n)] != key:
                        n += 1
                    new = "%s_%d" % (cid, n)
                    o["citation"]["id"] = new
                    seen.setdefault(new, key)
                return
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk({k: v for k, v in p.items() if k != "sources"})
    ids = {s["id"] for s in p["sources"]}
    for sid in sorted(seen):
        if sid not in ids:
            base = sid.rsplit("_", 1)[0]
            b = next(s for s in p["sources"] if s["id"] == base)
            e = dict(b); e["id"] = sid
            p["sources"].append(e)
split_ids(payload)
OUT.write_text(json.dumps(payload, indent=1, ensure_ascii=False))

summary = {}
for w in ("bear", "base", "bull"):
    sc = S[w]
    summary[w] = {k: (round(v, 6) if isinstance(v, float) else v) for k, v in sc.items() if k != "gm"}
    summary[w]["gm"] = sc["gm"]
    summary[w]["finagle"] = finagle(sc, w)[1:]
summary["unscaled"] = {"Q4U": Q4U, "FY26U": FY26U, "F27U": F27U, "Q4_25": Q4_25}
summary["views"] = payload["views"]
summary["unscaled_ebitda"] = UNSCALED_E
(HERE / "build_summary.json").write_text(json.dumps(summary, indent=1, default=str))
print(json.dumps(summary, indent=1, default=str)[:6000])
