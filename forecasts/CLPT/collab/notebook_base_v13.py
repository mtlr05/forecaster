import finagle as cmp

# Scenario copy. Edit this cell; leave the cell above as the base case.
# First variant: uncomment the margin-path forecast_ebitda and comment the growth-only call.

ticker = 'CLPT'
rd = 0.092
re = 0.10429
t = 0.21
te = None
shares = 32.05
price = 7.01
gt = 0.04929
roict = 0.25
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
    'revenue': [36.971, 48.999995473, 63.15001816571104, 122.03254755383783, 230.56744112038834, 319.88557873136887, 410.4263128210742],  # leave [0] if forecast_ebitda is commented; that call overwrites it
    'ebitda': [-15.17],  # TTM only, or a full list of year + 1 values
    'capex': [0.522],
    'dwc': [4.006],
    'sbc': [8.18, 8.0, 8.0, 8.0, 9.289596828568943, 10.579193657137886, 11.868790485706828, 13.158387314275771, 14.447984142844714, 15.737580971413657, 17.0271777999826, 18.316774628551542, 19.60637145712048, 20.895968285689428, 22.185565114258374, 23.475161942827313],
    'tax': [0.055],
    'da': [0.814],
    'debt': [49.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077, 74.077],
    'interest': [2.388],
    'cash': 67.923,
    'nol': 258.2,
    'noa': 0,
}

# gf: explicit EBITDA growth. Interpolated toward gt. Non-NaN prefix = explicit years.
# Growth-only: ebitda[i+1] = ebitda[i] * (1 + g[i]); revenue is 0.
# Margin path (me, mc, and gsnext all set), after the explicit gf years:
#   me = EBITDA/sales at the handoff; revenue = ebitda/me * (1+gs)
#   mc = incremental EBITDA / incremental sales
#   gsnext = sales growth in the first year after explicit EBITDA growth, then faded to gt
#   ebitda[i+1] = ebitda[i] * (1 + (mc/me) * gs[i]); me is updated to the new margin
ebitda_ttm = -15.17
gf = [0.552718, -0.170975, -1.614255, 4.936095, 0.693777, 0.416204]

# Comment this out when ebitda is already a full list. Keep revenue at [0] in that case.
# co.forecast_ebitda(ebitda_ttm, gf, financials)

me = 0.41614261373312317
mc = 0.5
gsnext = 0.15
co.forecast_ebitda(ebitda_ttm, gf, financials, me=me, mc=mc, gsnext=gsnext)

co.forecast_dwc(dwc_f=[4.006], wc0=6.912, financials=financials)

# co.forecast_sbc(sbc_f=financials['sbc'], sbc_rate_t=None, financials=financials)
# method None: 1, capex convergence over N years; it falls back to 2 (revenue anchor) or 3 (capex/EBITDA) when gt <= lam * inflation.
co.forecast_capex(capex_f=[0.522], method=None, lam=1, inflation=0.0209, financials=financials)

co.load_financials(financials=financials.copy())
co.fcf_from_ebitda()
# co.fcf_from_earnings(payout=1, gf=0, ROE=1)  # alternate path; do not combine with EBITDA

# co.fcf_to_acquire(adjust_cash=False, year_a=1, ebitda_frac=0.10, multiple=10, leverage=3, gnext=0.10, cap_frac=0.20)
# co.fcf_to_acquire(adjust_cash=False, year_a=2, ebitda_frac=0.10, multiple=10, leverage=3, gnext=0.10, cap_frac=0.20)
# co.noa_to_dispose(dnoa=0, tax=0, year_dis=1)
co.fcf_to_debt(leverage=2.0, year_d=3)

# Exactly one distribution method:
# co.fcf_to_allocate(price=price, dp='proportional', buybacks=None)
# co.fcf_to_buyback(price=price, dp='proportional')
# co.fcf_to_bs()

co.value()
co.display_fin()
