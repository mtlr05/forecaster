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

n = year + 1
financials = {
    'date': '2025-12-31',
    'revenue': [272.303, 358.997999977365, 700.0079998571222, 967.1349999477112, 1240.0260001946422, 1493.1030008163427, 1734.5760003886085, 1953.7500004994877],  # leave [0] if forecast_ebitda is commented; that call overwrites it
    'ebitda': [61.923],  # TTM only, or a full list of year + 1 values
    'capex': [0.887],
    'dwc': [-8.54],
    'sbc': [12.502],
    'tax': [3.771],
    'da': [18.906, 18.906, 18.906, 18.906, 18.906, 18.906],
    'debt': [378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345, 378.62794453974345],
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
gf = [-0.165899585, 3.779477251, 0.722652516, 0.469726328, 0.285769599, 0.211461956, 0.157721902]

# Comment this out when ebitda is already a full list. Keep revenue at [0] in that case.
# co.forecast_ebitda(ebitda_ttm, gf, financials)

me = 0.5768900827467497
mc = 0.672172
gsnext = 0.118038
co.forecast_ebitda(ebitda_ttm, gf, financials, me=me, mc=mc, gsnext=gsnext)

co.forecast_dwc(dwc_f=[-8.54], wc0=42.521, financials=financials)

co.forecast_sbc(sbc_f=[12.502], financials=financials)
# method None: 1, capex convergence over N years; it falls back to 2 (revenue anchor) or 3 (capex/EBITDA) when gt <= lam * inflation.
co.forecast_capex(capex_f=[0.887], method=None, lam=1, inflation=0.0224, financials=financials)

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
