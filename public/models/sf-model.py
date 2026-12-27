"""
R-04 San Francisco pro forma, revised December 26, 2026
The Setback · thesetback.org/reports/san-francisco

This file is the single source for every number in sf-report.md and sf-numbers.md.

Two cases:
  STANDARD  run()      Same engine and conventions as R-01, R-02, R-03 and /calculator.
  LOCAL     project()  San Francisco costs itemized, omitted costs added, any height.

Usage:
  python3 sf-model.py                         print every table as Markdown
  python3 sf-model.py --check sf-numbers.md   confirm each table is in the file, word for word

Input status: VERIFIED   published figure, read at the source
              DERIVED    calculated from published figures
              ESTIMATED  judgment, no direct source
              HYPOTHETICAL  a policy or price that does not exist today
"""
import sys

# ================================================================ inputs
UNITS = 40
MIX = {"studio": (0.25, 484), "one_br": (0.55, 697), "two_br": (0.20, 996)}
AVG_SF = sum(s * a for s, a in MIX.values())
EFFICIENCY = 0.80

BASE = dict(
    land=2_720_000,          # DERIVED   $68,000/unit x 40. One sale. Controller 2026, p. 3
    hard_psf=509,            # VERIFIED  5-story residential area. Controller 2026, p. 11
    parking_ratio=0.25,      # VERIFIED  Controller 2026, p. 9. Voluntary: no minimum exists
    parking_cost=90_000,     # DERIVED   $259/SF (Controller, p. 11) x about 350 SF
    approval_months=9,       # DERIVED   119 + 144 days, SF Standard, October 31, 2026
    construction_months=24,  # ESTIMATED
    loan_rate=0.080,         # ESTIMATED same in every city
    soft_pct=0.20,           # ESTIMATED same in every city
    soft_adj=0,              # dollars added to soft cost (used for the impact fee test)
    rent=4_250,              # VERIFIED  citywide average, all sizes. RentCafe/Yardi, $4,252
    vacancy=0.050,           # ESTIMATED 3.6% market vacancy plus an allowance
    other_income=0.03,       # ESTIMATED same in every city
    opex_per_unit=11_000,    # ESTIMATED excludes property tax
    tax_rate=0.0120,         # ESTIMATED 1% base plus voter-approved debt, rounded
    cap=0.0475,              # DERIVED   market average 4.79%, Matthews Q3 2026, rounded
    spread=0.0125,           # ESTIMATED same in every city
    iz_share=0.05,           # VERIFIED  SF Planning, effective August 22, 2026
    iz_rent=1_900,           # ESTIMATED
)
HURDLE = BASE["cap"] + BASE["spread"]

# City prototypes: Controller 2026, pp. 9-12. All VERIFIED.
# floors, units, unit SF, project GSF, efficiency, residential $/SF, parking $/SF,
# project $/SF, hard/unit, fees/unit, other soft/unit, total/unit, market rent, RLV/unit at 100% market
PROTO = {
    "4 stories, 13 units":  (4, 13, 852, 19_281, .80, 554, 267, 479, 754_600, 28_600, 176_500, 929_700, 4_238, -308_000),
    "5 stories":            (5, 45, 825, 53_031, .80, 509, 259, 481, 600_200, 18_900, 110_800, 729_700, 4_299, -131_000),
    "8 stories":            (8, 130, 825, 151_438, .80, 519, 356, 498, 613_200, 18_400, 105_300, 736_700, 4_664, -96_000),
    "13 stories":           (13, 227, 825, 265_469, .80, 615, 341, 581, 716_800, 18_700, 122_300, 857_700, 5_203, -144_000),
    "24 stories":           (24, 341, 825, 402_807, .78, 652, 360, 620, 771_500, 18_800, 128_300, 918_700, 5_053, -236_000),
}
TALL = ["5 stories", "8 stories", "13 stories", "24 stories"]
CITY_HURDLE = 0.06                     # VERIFIED Controller 2026, p. 12

# Hard cost per unit x units / (project GSF x project $/SF): the city's own uplift.
UPLIFT = {k: p[8] * p[1] / (p[3] * p[7]) - 1 for k, p in PROTO.items()}   # DERIVED
FEE_INTERIM = 18_900                   # VERIFIED Controller 2026, p. 12
FEE_NOW = FEE_INTERIM * 0.33 / 0.67    # ESTIMATED if all of it is Article 4 and the 33% interim cut was in it

# Rents. RentCafe/Yardi citywide by type VERIFIED. New-building listings VERIFIED as asking prices.
RENTS = {
    "Conservative": (2_975, 3_599, 4_947),   # Ventana, 99 Ocean Ave, Dec 9 2026
    "Central":      (3_199, 4_105, 5_289),   # citywide average by unit type
    "Optimistic":   (4_318, 4_330, 5_838),   # Quincy, 555 Bryant St
}
def blend(t):
    return sum(r * s for r, (s, _) in zip(t, MIX.values()))

LOCAL_RENT = blend(RENTS["Central"])   # DERIVED
CITY_AVG_SF = 734                      # VERIFIED RentCafe average apartment size
RLB = {"Los Angeles": (270, 440, 30_100), "San Francisco": (420, 700, 37_803)}   # VERIFIED RLB Q1 2026
RAND = {"Los Angeles": 2.5, "San Francisco Bay Area": 3.0}                       # VERIFIED multiples of Texas

TT_NOW, TT_MAR = 0.06, 0.04            # VERIFIED rate at $25M+; 4% from March 1, 2027
SELL = 0.01                            # ESTIMATED brokerage and closing
LEASE_UP = 6                           # ESTIMATED months
GF_SHARE, CITY_SHARE, ERAF, SFUSD = 0.55588206, 0.64588206, 0.25330113, 0.07698857   # VERIFIED

# ================================================================ standard engine
def run(**over):
    p = {**BASE, **over}
    gsf = UNITS * AVG_SF / EFFICIENCY
    hard = gsf * p["hard_psf"]
    parking = UNITS * p["parking_ratio"] * p["parking_cost"]
    soft = (p["land"] + hard + parking) * p["soft_pct"] + p["soft_adj"]
    ac = p["land"] * p["loan_rate"] * p["approval_months"] / 12
    cc = (hard + parking + soft) * 0.5 * p["loan_rate"] * p["construction_months"] / 12
    tdc = p["land"] + hard + parking + soft + ac + cc
    iz = round(UNITS * p["iz_share"])
    gpr = 12 * ((UNITS - iz) * p["rent"] + iz * p["iz_rent"])
    egi = gpr * (1 + p["other_income"]) * (1 - p["vacancy"])
    opex = p["opex_per_unit"] * UNITS
    noi = (egi - opex) / (1 + p["tax_rate"] / p["cap"])   # tax solved together with value
    value = noi / p["cap"]
    return dict(gsf=gsf, land=p["land"], hard=hard, parking=parking, soft=soft, ac=ac, cc=cc, tdc=tdc,
                gpr=gpr, other=gpr * p["other_income"], vac=gpr * (1 + p["other_income"]) * p["vacancy"],
                egi=egi, opex=opex, tax=value * p["tax_rate"], noi=noi, value=value,
                roc=noi / tdc, need=p["cap"] + p["spread"])

def solve(f, lo, hi):
    a = f(lo)
    assert a * f(hi) < 0, "no root in range"
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) * a > 0: lo = m
        else: hi = m
    return (lo + hi) / 2

def breakeven(var, lo, hi, **o):
    return solve(lambda x: run(**{**o, var: x})["roc"] - run(**{**o, var: x})["need"], lo, hi)

def residual_land(**o):
    r0, r1 = run(**{**o, "land": 0}), run(**{**o, "land": 1})
    return (r0["noi"] / r0["need"] - r0["tdc"]) / (r1["tdc"] - r0["tdc"])

# ================================================================ local engine
def project(units=UNITS, sf=AVG_SF, eff=.80, psf=509, park_psf=259, uplift=None, rent=None, land=None,
            fee=None, soft_ratio=None, months=24, approval=9, opex=11_000, iz=.05, iz_rent=1_900,
            interest=True, lease_up=LEASE_UP, reserve_months=3):
    """Itemized San Francisco building. Adds costs the standard engine leaves out."""
    uplift = UPLIFT["5 stories"] if uplift is None else uplift
    rent = LOCAL_RENT if rent is None else rent
    land = BASE["land"] if land is None else land
    fee = FEE_NOW if fee is None else fee
    soft_ratio = PROTO["5 stories"][10] / PROTO["5 stories"][8] if soft_ratio is None else soft_ratio
    r = BASE["loan_rate"]
    resid = units * sf / eff * psf
    parking = units * .25 * 350 * park_psf
    allowance = (resid + parking) * uplift
    hard = resid + parking + allowance
    soft, fees = hard * soft_ratio, fee * units
    n = round(units * iz)
    egi = 12 * ((units - n) * rent + n * iz_rent) * 1.03 * .95
    noi = (egi - opex * units) / (1 + BASE["tax_rate"] / BASE["cap"])
    land_carry = land * r * (approval + months) / 12 if interest else 0
    build_carry = (hard + soft + fees) * .5 * r * months / 12 if interest else 0
    before = land + hard + soft + fees + land_carry + build_carry
    # interest on the full cost while filling, less income at half occupancy on average
    lease = before * r * lease_up / 12 - .5 * noi * lease_up / 12 if interest else 0
    reserve = opex * units * reserve_months / 12
    tdc = before + lease + reserve
    return dict(units=units, land=land, resid=resid, parking=parking, allowance=allowance, soft=soft, fees=fees,
                land_carry=land_carry, build_carry=build_carry, lease=lease, reserve=reserve, tdc=tdc,
                noi=noi, value=noi / BASE["cap"], roc=noi / tdc)

def project_rlv(**k):
    a, b = project(**{**k, "land": 0}), project(**{**k, "land": 1_000_000})
    return (a["noi"] / HURDLE - a["tdc"]) / ((b["tdc"] - a["tdc"]) / 1_000_000)

# ================================================================ fixed-site height test
SITE_SF = 25_000                       # HYPOTHETICAL site. Holds the floor plates the city's prototypes imply
PLATE = {"5 stories": 18_750, "8 stories": 18_750, "13 stories": 18_750, "24 stories": 16_800}
MONTHS = {"5 stories": 24, "8 stories": 24, "13 stories": 30, "24 stories": 36}   # ESTIMATED
RENT_UP = None                         # set below: size-adjusted citywide rent / city study rent

def interp_rent(sf):
    """Citywide average rent for a unit of `sf`, between the 1BR (682 SF) and 2BR (1,016 SF) averages."""
    return 4_105 + (sf - 682) / (1_016 - 682) * (5_289 - 4_105)
RENT_UP = interp_rent(825) / PROTO["5 stories"][12]

def site_units(k):
    f, u, sf, gsf, eff = PROTO[k][:5]
    return int(f * PLATE[k] * (u * sf / gsf) / sf)     # keeps each prototype's parking, retail and common share

SITE_LAND = 68_000 * site_units("5 stories")           # HYPOTHETICAL: the 5-story land price, fixed for the site

def city_method(k, rent_factor=1.0, land_per_unit=0.0):
    """City cost, rent and implied operating margin. The margin is backed out of the city's own residual land value."""
    p = PROTO[k]
    noi0 = (p[13] + p[11]) * CITY_HURDLE               # NOI per unit that yields the published residual
    margin = noi0 / (p[12] * 12)
    noi = p[12] * 12 * rent_factor * margin
    return dict(noi=noi, margin=margin, roc=noi / (p[11] + land_per_unit), rlv=noi / CITY_HURDLE - p[11],
                need_rent=(p[11] + land_per_unit) * CITY_HURDLE / noi0 - 1)

def local_height(k, land=None):
    p, u = PROTO[k], site_units(k)
    kw = dict(units=u, sf=p[2], eff=p[4], psf=p[5], park_psf=p[6], uplift=UPLIFT[k], rent=p[12] * RENT_UP,
              soft_ratio=p[10] / p[8], months=MONTHS[k], iz_rent=2_100,
              lease_up=max(6, u / 20))                 # ESTIMATED 20 leases a month
    return project(**kw, land=SITE_LAND if land is None else land), project_rlv(**kw)

# ================================================================ cash flow
def irr(flows):
    f = lambda r: sum(c / (1 + r) ** t for t, c in enumerate(flows))
    if sum(flows) <= 0: return solve(f, -.2, 0.0) if f(-.2) * f(0.0) < 0 else float("nan")
    return solve(f, 0.0, .2)

def dcf(grant=0, tt=TT_MAR, ltc=.60, noi_mult=1.0):
    """Monthly, no rent growth. Buy land, 9 months approval, 24 build, 6 lease-up, sell."""
    b = run()
    noi = b["noi"] * noi_mult
    value = noi / BASE["cap"]
    spend = [0.0] * 40
    spend[0] = b["land"]
    for t in range(10, 34): spend[t] = (b["hard"] + b["parking"] + b["soft"] - grant) / 24
    income = [0.0] * 40
    for i, t in enumerate(range(34, 40)): income[t] = noi / 12 * (i + .5) / 6
    sale = value * (1 - tt - SELL)
    un = [i - s for i, s in zip(income, spend)]
    un[39] += sale
    # equity first, then an 8% loan with interest added to the balance
    equity_left, bal, lev = sum(spend) * (1 - ltc), 0.0, []
    for t in range(40):
        bal *= 1 + BASE["loan_rate"] / 12
        e = min(spend[t], equity_left); equity_left -= e
        bal += spend[t] - e - income[t]
        lev.append(-e)
    lev[39] += sale - bal
    a = lambda m: (1 + irr(m)) ** 12 - 1
    put = -sum(x for x in lev if x < 0)
    return dict(un=a(un), lev=a(lev) if lev[39] > 0 else float("nan"),
                mult=max(0, lev[39]) / put, profit=sum(lev), sale=sale)

def pv_growing(first, g, d, n=None):
    if n is None: return first / (d - g)
    return first * (1 - ((1 + g) / (1 + d)) ** n) / (d - g)

def loan_value(per_unit, rate, market, years=5, disc=.08):
    save = per_unit * (market - rate)
    return save, save * (1 - (1 + disc) ** -years) / disc

# ================================================================ policy cases
def density(x):                        # same site price spread over x times the homes
    return dict(land=BASE["land"] / x)
FEE_CUT = dict(soft_adj=-FEE_NOW * UNITS)
REG = dict(approval_months=2, iz_share=0.0, **FEE_CUT, **density(1.5))          # HYPOTHETICAL
OLD = dict(approval_months=25, iz_share=.15, soft_adj=(FEE_INTERIM - FEE_NOW) * UNITS)
OLD_RENT = 3_583
LA_INDEX = RLB["Los Angeles"][2] / RLB["San Francisco"][2]
LA_RAND = RAND["Los Angeles"] / RAND["San Francisco Bay Area"]

def years(rent_g, cost_g, expense_g=0.0):
    """Years of steady growth until the standard case earns the hurdle. expense_g also moves affordable rents."""
    tdc = run()["tdc"]
    def f(t):
        r = run(rent=BASE["rent"] * (1 + rent_g) ** t, opex_per_unit=BASE["opex_per_unit"] * (1 + expense_g) ** t,
                iz_rent=BASE["iz_rent"] * (1 + expense_g) ** t)
        return r["noi"] / (tdc * (1 + cost_g) ** t) - HURDLE
    return solve(f, 0, 80)

# ================================================================ formatting
def m(x): return f"−${-x:,.0f}" if x < -.5 else f"${abs(x):,.0f}"
def pc(x, d=2): return (f"−{-x*100:.{d}f}%" if x < 0 else f"{x*100:.{d}f}%") if x == x else "Equity wiped out"
def pts(x): return f"{'−' if x < -5e-5 else '+'}{abs(x)*100:.2f}"
def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] +
                     ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])

b = run(); GAP = b["need"] - b["roc"]; L = project()
SUBSIDY = b["tdc"] - b["noi"] / b["need"]
DEFICIT = b["tdc"] - b["value"]
RISK = b["value"] - b["noi"] / b["need"]
share = lambda r: f"{(r['roc'] - b['roc']) / GAP:.0%}"

def tables():
    T = {}
    T["cost"] = table(["Line", "Basis", "Amount"], [
        ("Land", "$68,000/unit", m(b["land"])),
        ("Building hard cost", f"$509/SF × {b['gsf']:,.0f} SF", m(b["hard"])),
        ("Parking", "10 × $90,000", m(b["parking"])),
        ("Soft cost", "20% of land + hard + parking", m(b["soft"])),
        ("Approval carry", "Land only, 9 months at 8.0%", m(b["ac"])),
        ("Construction carry", "Half of hard + parking + soft, 24 months at 8.0%", m(b["cc"])),
        ("**Total development cost**", "", f"**{m(b['tdc'])} ({m(b['tdc']/UNITS)}/unit)**")])
    T["income"] = table(["Line", "Basis", "Amount"], [
        ("Gross potential rent", "38 market + 2 affordable units", m(b["gpr"])),
        ("Other income", "3% of rent", m(b["other"])),
        ("Vacancy and credit loss", "5% of rent + other", m(-b["vac"])),
        ("**Effective gross income**", "", f"**{m(b['egi'])}**"),
        ("Operating expenses", "$11,000/unit, excludes tax", m(-b["opex"])),
        ("Property tax", "1.20% of value, solved with value", m(-b["tax"])),
        ("**Net operating income**", "", f"**{m(b['noi'])}**"),
        ("Value at a 4.75% cap rate", "", f"{m(b['value'])} ({m(b['value']/UNITS)}/unit)"),
        ("**Return on cost**", "Net operating income ÷ total cost", f"**{pc(b['roc'])}**")])
    T["three"] = table(["Measure", "Amount", "Per unit", "What it says"], [
        ("Value shortfall", m(DEFICIT), m(DEFICIT/UNITS), "Cost minus finished value. Paying only this leaves the builder with zero profit."),
        ("Profit and risk margin", m(RISK), m(RISK/UNITS), "What a 6.00% yield requires on top of breaking even."),
        ("**Subsidy to reach 6.00%**", f"**{m(SUBSIDY)}**", f"**{m(SUBSIDY/UNITS)}**", "The two lines above, added.")])
    rows = []
    for h in (.0475, .0525, .055, .0575, .06, .0625, .065):
        sub = b["tdc"] - b["noi"] / h
        be = solve(lambda x: run(rent=x)["roc"] - h, 1000, 15000)
        d = dcf(noi_mult=run(rent=be)["noi"] / b["noi"])
        rows.append((pc(h), f"{h/BASE['cap']-1:.0%}", m(max(0, sub)), m(be), pc(d["un"], 1), pc(d["lev"], 1)))
    T["hurdle"] = table(["Required yield on cost", "Value above cost", "Subsidy needed", "Breakeven rent", "Unleveraged IRR at that rent", "Leveraged equity IRR at that rent"], rows)
    d0, d6 = dcf(), dcf(grant=SUBSIDY)
    T["dcf"] = table(["Case", "Yield on cost", "Unleveraged IRR", "Leveraged equity IRR", "Profit after sale"], [
        ("As modeled", pc(b["roc"]), pc(d0["un"], 1), pc(d0["lev"], 1), m(d0["profit"])),
        (f"With a {m(SUBSIDY)} grant", "6.00%", pc(d6["un"], 1), pc(d6["lev"], 1), m(d6["profit"]))])
    std = [("Washington, D.C.", 408_207, .7079, .0372, .0650), ("Los Angeles", 539_660, .6695, .0318, .0600), ("Detroit", 248_067, .3194, .0224, .0825)]
    q = run(hard_psf=560)
    T["cities"] = table(["City", "Cost per unit", "Value ÷ cost", "Earns", "Needs", "Gap (points)"],
        [(c, m(x), f"{v:.0%}", pc(r), pc(n), f"{(n-r)*100:.2f}") for c, x, v, r, n in std] +
        [("**San Francisco, standard case**", m(b["tdc"]/UNITS), f"{b['value']/b['tdc']:.0%}", pc(b["roc"]), "6.00%", f"{GAP*100:.2f}"),
         ("San Francisco, RLB midpoint cost ($560/SF)", m(q["tdc"]/UNITS), f"{q['value']/q['tdc']:.0%}", pc(q["roc"]), "6.00%", f"{(.06-q['roc'])*100:.2f}")])
    n = project(interest=False)
    T["local"] = table(["Line", "Basis", "Amount", "In standard case?"], [
        ("Land", "$68,000/unit", m(L["land"]), "Yes"),
        ("Residential hard cost", "$509/SF", m(L["resid"]), "Yes"),
        ("Parking", "10 spaces × 350 SF × $259", m(L["parking"]), "Yes"),
        ("City study's uplift on hard cost", f"{UPLIFT['5 stories']:.1%}", m(L["allowance"]), "No"),
        ("Other soft cost", f"{PROTO['5 stories'][10]/PROTO['5 stories'][8]:.1%} of hard cost, city study", m(L["soft"]), "Yes, at 20%"),
        ("Impact fees", f"{m(FEE_NOW)}/unit", m(L["fees"]), "Inside the 20%"),
        ("Land interest", "33 months: approval and construction", m(L["land_carry"]), "9 months only"),
        ("Construction interest", "Average half drawn, 24 months", m(L["build_carry"]), "Yes"),
        ("Lease-up", "6 months of interest, less partial rent", m(L["lease"]), "No"),
        ("Operating reserve", "3 months of expenses", m(L["reserve"]), "No"),
        ("**Total development cost**", "", f"**{m(L['tdc'])} ({m(L['tdc']/UNITS)}/unit)**", m(b["tdc"])),
        ("Market rent", "By unit type, section 6", m(LOCAL_RENT), "$4,250"),
        ("Net operating income", "", m(L["noi"]), m(b["noi"])),
        ("**Return on cost**", "", f"**{pc(L['roc'])}**", pc(b["roc"])),
        ("Return on cost if the city's soft costs already include interest", "Removes all three interest lines", pc(n["roc"]), "")])
    T["rent_types"] = table(["Scenario", "Studio", "One-bed", "Two-bed", "Weighted (25/55/20)", "Source"], [
        (k, m(v[0]), m(v[1]), m(v[2]), f"**{m(blend(v))}**", s) for (k, v), s in zip(RENTS.items(),
        ["Ventana, 99 Ocean Ave, December 9, 2026", "Citywide average by unit type", "Quincy, 555 Bryant St, starting prices"])])
    rr = []
    for k, x in [(k, blend(v)) for k, v in RENTS.items()] + [("Citywide average, all sizes (standard case)", 4_250)]:
        s, l = run(rent=x), project(rent=x)
        rr.append((k, m(x), pc(s["roc"]), m(s["tdc"] - s["noi"]/.06), pc(l["roc"])))
    T["rent_cases"] = table(["Scenario", "Rent", "Standard case return", "Subsidy to reach 6.00%", "Local case return"], rr)
    a, c, e = 4_250/AVG_SF, LOCAL_RENT/AVG_SF, interp_rent(825)/825
    T["psf"] = table(["Step", "Rent per SF", "Difference"], [
        ("Standard case: $4,250 on a 704 SF average unit", f"${a:.2f}", ""),
        ("Same source, priced by unit type", f"${c:.2f}", f"−${a-c:.2f}: a citywide average for a 734 SF unit was applied to smaller units"),
        ("Same source, for an 825 SF unit like the city's", f"${e:.2f}", f"−${c-e:.2f}: smaller units rent for more per SF"),
        ("City study, 5-story prototype", "$5.22", f"−${e-5.22:.2f}: unexplained. Timing, location, building quality and method cannot be separated")])
    T["proto"] = table(["City prototype", "Units", "Hard cost/SF", "Cost per unit before land", "Market rent", "Implied operating margin", "Residual land per unit", "Rent increase to reach zero"],
        [(k, p[1], f"${p[5]}", m(p[11]), m(p[12]), f"{city_method(k)['margin']:.0%}", m(p[13]), f"{city_method(k)['need_rent']:+.0%}") for k, p in PROTO.items()])
    T["controlled"] = table(["Height", "Hard cost", "Rent", "Return, same rent", "Return, height premium"],
        [(k, f"${PROTO[k][5]}/SF", m(4_250*PROTO[k][12]/PROTO['5 stories'][12]), pc(run(hard_psf=PROTO[k][5])["roc"]),
          pc(run(hard_psf=PROTO[k][5], rent=4_250*PROTO[k][12]/PROTO['5 stories'][12])["roc"])) for k in TALL])
    f1, f2 = [], []
    for k in TALL:
        u = site_units(k); lpu = SITE_LAND/u
        x, y = city_method(k, 1, lpu), city_method(k, RENT_UP, lpu)
        f1.append((k, u, m(lpu), pc(city_method(k)["roc"]), pc(x["roc"]), m(x["rlv"]*u), pc(y["roc"]), m(y["rlv"]*u)))
        z, rl = local_height(k); z0, _ = local_height(k, 0)
        f2.append((k, u, f"{MONTHS[k]} months", m(z["tdc"]/u), pc(z0["roc"]), pc(z["roc"]), m(rl), m(rl/u)))
    T["site_city"] = table(["Height", "Homes on the site", "Land per home", "Return, free land", "Return, fixed land price", "Residual land, whole site", "Return, 2026 rent update", "Residual land, 2026 rent update"], f1)
    T["site_local"] = table(["Height", "Homes on the site", "Construction", "Cost per home", "Return, free land", "Return, fixed land price", "Residual land, whole site", "Residual land per home"], f2)
    la = lambda f: run(hard_psf=509*f)
    T["la"] = table(["Comparison", "Los Angeles", "San Francisco", "SF premium", "SF model at LA-equivalent cost", "Return on cost"], [
        ("RLB range midpoints, Q1 2026", "$355", "$560", f"{560/355-1:.0%}", f"${509*355/560:.0f}/SF", pc(la(355/560)["roc"])),
        ("RLB cost index, January 2026", "30,100", "37,803", f"{1/LA_INDEX-1:.0%}", f"${509*LA_INDEX:.0f}/SF", pc(la(LA_INDEX)["roc"])),
        ("RAND, total cost against Texas", "2.5×", "3.0× (Bay Area)", f"{1/LA_RAND-1:.0%}", f"${509*LA_RAND:.0f}/SF", pc(la(LA_RAND)["roc"]))])
    lev = [("Approval 9 → 2 months", "Process", dict(approval_months=2)),
           ("No affordable set-aside", "Regulation", dict(iz_share=0.0)),
           ("Impact fees to zero", "Regulation", FEE_CUT),
           ("50% more homes on the same site", "Regulation, if land price holds", density(1.5)),
           ("**Modeled regulatory package** (all four)", "", REG),
           ("No parking", "Developer choice. No minimum since 2019", dict(parking_ratio=0.0)),
           ("Free land", "Physical scarcity and past zoning", dict(land=0)),
           ("Hard cost down 10%", "Mixed", dict(hard_psf=509*.9)),
           ("Hard cost down 20%", "Mixed", dict(hard_psf=509*.8)),
           ("Construction 24 → 18 months", "Mixed", dict(construction_months=18)),
           ("Construction loan 8.0% → 6.5%", "Capital markets", dict(loan_rate=.065))]
    T["levers"] = table(["Lever", "Mechanism", "Return on cost", "Change", "Share of gap"],
        [(n_, k, pc(run(**o)["roc"]), pts(run(**o)["roc"]-b["roc"]), share(run(**o))) for n_, k, o in lev])
    acc, rows = {}, [("Base", pc(b["roc"]), "0%")]
    for n_, o in [("+ Approval in 2 months", dict(approval_months=2)), ("+ No set-aside", dict(iz_share=0.)), ("+ No impact fees", FEE_CUT), ("+ 50% more homes (full package)", density(1.5)), ("+ No parking (developer choice)", dict(parking_ratio=0.)), ("+ Hard cost down 10%", dict(hard_psf=509*.9)), ("+ Hard cost down 20% in total", dict(hard_psf=509*.8))]:
        acc.update(o); rows.append((n_, pc(run(**acc)["roc"]), share(run(**acc))))
    T["stack"] = table(["Step", "Return on cost", "Gap closed"], rows)
    T["density"] = table(["Homes on the same site", "Land per home", "Return on cost", "Share of gap", "Package return"],
        [(f"{x:.2f}×".replace(".00×", "×").replace("50×", "5×"), m(68_000/x), pc(run(**density(x))["roc"]), share(run(**density(x))), pc(run(**{**REG, **density(x)})["roc"])) for x in (1, 1.25, 1.5, 2, 3)])
    grid = {(r_, s_): run(rent=rv, **o)["roc"] for r_, rv in (("old", OLD_RENT), ("new", 4_250)) for s_, o in (("old", OLD), ("new", {}))}
    T["counter"] = table(["", "Rent a year ago ($3,583)", "Current rent ($4,250)", "Effect of rent"], [
        ("Earlier rules", pc(grid["old","old"]), pc(grid["new","old"]), pts(grid["new","old"]-grid["old","old"])),
        ("Current rules", pc(grid["old","new"]), pc(grid["new","new"]), pts(grid["new","new"]-grid["old","new"])),
        ("Effect of rules", pts(grid["old","new"]-grid["old","old"]), pts(grid["new","new"]-grid["new","old"]), "")])
    tr = []
    for n_, t in [("Today, 6% (through February 28, 2027)", TT_NOW), ("From March 1, 2027, 4% (enacted)", TT_MAR), ("First sale exempt (proposed)", 0.0)]:
        x, y = dcf(tt=t), dcf(tt=t, grant=SUBSIDY)
        tr.append((n_, m(b["value"]*t), m(x["sale"]), m(x["profit"]), pc(y["lev"], 1)))
    T["transfer"] = table(["Case", "Tax on this sale", "Sale proceeds after tax and 1% costs", "Profit, no subsidy", "Leveraged IRR if subsidized to 6.00%"], tr)
    ab = []
    for n_, yrs, part in [("10 years, full", 10, 1), ("15 years, full", 15, 1), ("20 years, full", 20, 1), ("15 years, half", 15, .5), ("30 years, city share only", 30, CITY_SHARE / 1.2), ("Permanent, full", None, 1)]:
        pv, pub = pv_growing(b["tax"]*part, .02, .08, yrs), pv_growing(b["tax"]*part, .02, .04, yrs)
        ab.append((n_, m(b["tax"]*part), m(pv), f"{pv/SUBSIDY:.0%}", pc(b["noi"]/(b["tdc"]-pv)), m(pub), m(pub/UNITS)))
    T["abate"] = table(["Abatement", "First-year tax waived", "Worth to the builder today (8%)", "Share of subsidy covered", "Return on cost after that value", "Cost to government today (4%)", "Cost per home"], ab)
    pv15, pub15 = pv_growing(b["tax"], .02, .08, 15), pv_growing(b["tax"], .02, .04, 15)
    save, pvl = loan_value(100_000, .03, .08); save2, pvl2 = loan_value(100_000, .03, .12)
    T["tools"] = table(["Tool", "Public or fund money per home", "Closes how much of the $" + f"{SUBSIDY/UNITS:,.0f}" + " gap", "Money comes back?"], [
        ("Upfront grant", m(SUBSIDY/UNITS), "100%", "No"),
        ("15-year full abatement", f"{m(pub15/UNITS)} in forgone tax", f"{pv15/SUBSIDY:.0%}", "No. Taxes resume in year 16"),
        ("$100,000 loan at 3% for 5 years, replacing 8% debt", "$100,000 lent", f"{pvl/(SUBSIDY/UNITS):.0%}", "Yes, if repaid"),
        ("Same loan, replacing 12% money", "$100,000 lent", f"{pvl2/(SUBSIDY/UNITS):.0%}", "Yes, if repaid")])
    T["free"] = table(["Share of aided homes that would have been built anyway", "Cost per additional home, 15-year abatement", "Cost per additional home, grant"],
        [(f"{s:.0%}", m(pub15/UNITS/(1-s)), m(SUBSIDY/UNITS/(1-s))) for s in (0, .25, .5)])
    T["loan"] = table(["Per home, $100,000 lent at 3% for 5 years", "Replacing 8% debt", "Replacing 12% money"], [
        ("Interest saved each year", m(save), m(save2)), ("Value of the savings today (8%)", m(pvl), m(pvl2)),
        ("Share of the subsidy gap closed", f"{pvl/(SUBSIDY/UNITS):.0%}", f"{pvl2/(SUBSIDY/UNITS):.0%}"),
        ("Gap left", m(SUBSIDY/UNITS-pvl), m(SUBSIDY/UNITS-pvl2))])
    def cyc(per, n_): return sum(240e6 * .98**i / per for i in range(n_))
    T["recycle"] = table(["Loan per home", "One round", "Two rounds (about 10 years)", "Three rounds (about 15 years)"],
        [(m(p_) + note, *(f"{cyc(p_, i):,.0f}" for i in (1, 2, 3))) for p_, note in ((96_000, " (implied by the fund's 2,500-home goal)"), (200_000, ""), (300_000, " (the first loan: $30M for 100 homes)"))])
    T["break"] = table(["Variable", "Needed for 6.00%", "Standard case"], [
        ("Market rent", f"{m(breakeven('rent',1e3,15e3))} ({breakeven('rent',1e3,15e3)/4250-1:+.0%})", "$4,250"),
        ("Market rent, after regulatory package", f"{m(breakeven('rent',1e3,15e3,**REG))} ({breakeven('rent',1e3,15e3,**REG)/4250-1:+.0%})", "$4,250"),
        ("Market rent, free land", f"{m(breakeven('rent',1e3,15e3,land=0))} ({breakeven('rent',1e3,15e3,land=0)/4250-1:+.0%})", "$4,250"),
        ("Market rent, local case", f"{m(LR)} ({LR/LOCAL_RENT-1:+.0%})", m(LOCAL_RENT) + " (local)"),
        ("Hard cost per SF", f"{m(breakeven('hard_psf',10,900))} ({breakeven('hard_psf',10,900)/509-1:.0%})".replace("(-", "(−"), "$509"),
        ("Hard cost per SF, after regulatory package", f"{m(breakeven('hard_psf',10,900,**REG))} ({breakeven('hard_psf',10,900,**REG)/509-1:.0%})".replace("(-", "(−"), "$509"),
        ("Total cost", f"{m(b['noi']/.06)} ({m(b['noi']/.06/UNITS)}/unit)", m(b["tdc"])),
        ("Land price", m(residual_land()), "$2,720,000"),
        ("Land price, after regulatory package", m(residual_land(**{k: v for k, v in REG.items() if k != 'land'})), "$2,720,000")])
    T["sens"] = table(["Change", "Earns", "Needs", "Breakeven rent"], [(n_, pc(run(**o)["roc"]), pc(run(**o)["need"]), m(breakeven("rent", 1e3, 15e3, **o))) for n_, o in [
        ("Standard case", {}), ("Operating expenses $8,000/unit", dict(opex_per_unit=8_000)), ("Cap rate 4.25%", dict(cap=.0425)), ("Cap rate 5.25%", dict(cap=.0525)),
        ("Hard cost $560/SF", dict(hard_psf=560)), ("Land $4,500,000", dict(land=4_500_000)), ("Approval 25 months", dict(approval_months=25))]])
    T["years"] = table(["Annual rent growth", "All costs flat", "Development cost up 3% a year, expenses and affordable rents fixed", "Development cost, expenses and affordable rents all up 3% a year"],
        [(n_, *(f"{years(g, c, x):.1f}" for c, x in ((0, 0), (.03, 0), (.03, .03)))) for n_, g in (("5%", .05), ("18.7% (last 12 months)", .187))])
    return T

LR = solve(lambda x: project(rent=x)["roc"] - .06, 1000, 15000)

if __name__ == "__main__":
    T = tables()
    if len(sys.argv) == 3 and sys.argv[1] == "--check":
        text = open(sys.argv[2], encoding="utf-8").read()
        bad = [k for k, v in T.items() if v not in text]
        print(f"{len(T) - len(bad)} of {len(T)} tables match." + (f" Missing: {bad}" if bad else ""))
        sys.exit(bool(bad))
    for k, v in T.items(): print(f"\n### {k}\n\n{v}")
