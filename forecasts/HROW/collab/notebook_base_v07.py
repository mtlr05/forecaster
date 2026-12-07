import finagle as cmp

# Scenario copy. Edit this cell; leave the cell above as the base case.
# First variant: uncomment the margin-path forecast_ebitda and comment the growth-only call.

ticker = 'HROW'
rd = 0.09672
re = 0.10603
t = 0.21
te = None
shares = 37.229705
price = 28.3
gt = 0.05103
roict = 0.15
year = 15
dividend = 0

co = cmp.company(
    ticker=ticker, rd=rd, re=re, t=t, te=te,
    shares=shares, price=price, gt=gt, roict=roict,
    year=year, dividend=dividend,
)

# FY2025 10-K. AssetsCurrent - (CashAndCashEquivalentsAtCarryingValue) - (LiabilitiesCurrent - 0).
# Short-term investments and current debt were not in the filing. dwc0 is that balance minus 2024-12-31.
wc0 = 42.521
dwc0 = -8.54

n = year + 1
financials = {
    'date': '2025-12-31',
    'revenue': [272.303, 347.06600002266305, 664.5620000968172, 898.6890003395662, 1125.3910006425767, 1353.3400011887072, 1582.0680015563107, 1759.7010020465077],  # leave [0] if forecast_ebitda is commented; that call overwrites it
    'ebitda': [61.923],  # TTM only, or a full list of year + 1 values
    'capex': [0.887],
    'dwc': [dwc0],
    'sbc': [12.502],
    'tax': [3.771],
    'da': [18.906],
    'debt': [364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708, 364.4342838591708],
    'interest': [24.18],
    'cash': 72.927,
    'nol': 0,
    'noa': 0,
}

# gf: explicit EBITDA growth. Interpolated toward gt. Non-NaN prefix = explicit years.
# Growth-only: ebitda[i+1] = ebitda[i] * (1 + g[i]); revenue is 0.
# Margin path (me, mc, and gsnext all set), after the explicit gf years:
#   me = EBITDA/sales at the handoff; revenue = ebitda/me * (1+gs)
#   mc = incremental EBITDA / incremental sales
#   gsnext = sales growth in the first year after explicit EBITDA growth, then faded to gt
#   ebitda[i+1] = ebitda[i] * (1 + (mc/me) * gs[i]); me is updated to the new margin
ebitda_ttm = 61.923
gf = [-0.313954427, 4.110376159, 0.708096306, 0.443170112, 0.293987836, 0.227505679, 0.141889126]

# Comment this out when ebitda is already a full list. Keep revenue at [0] in that case.
# co.forecast_ebitda(ebitda_ttm, gf, financials)

me = 0.5516028005540413
mc = 0.655824
gsnext = 0.106135
co.forecast_ebitda(ebitda_ttm, gf, financials, me=me, mc=mc, gsnext=gsnext)

co.forecast_sbc(sbc_f=[12.502], financials=financials)
co.forecast_dwc(dwc_f=[dwc0], financials=financials, wc0=wc0)
# method omitted: 1 when revenue was forecast, 2 when revenue stays 0.
co.forecast_capex(capex_f=[0.887], method=1, lam=1, inflation=0.0224, financials=financials)

co.load_financials(financials=financials.copy())
co.fcf_from_ebitda()
# co.fcf_from_earnings(payout=1, gf=0, ROE=1)  # alternate path; do not combine with EBITDA

# co.fcf_to_acquire(adjust_cash=False, year_a=1, ebitda_frac=0.10, multiple=10, leverage=3, gnext=0.10, cap_frac=0.20)
# co.fcf_to_acquire(adjust_cash=False, year_a=2, ebitda_frac=0.10, multiple=10, leverage=3, gnext=0.10, cap_frac=0.20)
# co.noa_to_dispose(dnoa=0, tax=0, year_dis=1)
co.fcf_to_debt(leverage=2.5, year_d=3)

# Exactly one distribution method:
# co.fcf_to_allocate(price=price, dp='proportional', buybacks=None)
# co.fcf_to_buyback(price=price, dp='proportional')
# co.fcf_to_bs()

co.value()
co.display_fin()
