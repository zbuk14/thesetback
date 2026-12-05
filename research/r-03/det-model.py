"""
R-03 Detroit pro forma
The Setback · thesetback.org/reports/detroit

Same engine as R-01 (D.C.), R-02 (Los Angeles) and the /calculator page.
Inputs match cities.det in src/data/city-proforma.json.

Conventions (identical across every city):
  1. Soft costs are a percent of land + building hard cost + parking.
  2. Approval carry is charged on land only. Nothing else is bought yet.
  3. Construction carry is charged on the average drawn balance (half of
     hard + parking + soft) over the build period.
  4. Property tax is a percent of the building's value, and value depends
     on NOI after tax, so tax is solved together with value.
  5. Value = NOI / exit cap rate. Required return = cap rate + spread.

Run: python3 det-model.py
"""

# ---------------------------------------------------------------- inputs
UNITS = 40
MIX = {"studio": (0.25, 484), "one_br": (0.55, 697), "two_br": (0.20, 996)}
EFFICIENCY = 0.80

BASE = dict(
    land=500_000,          # ESTIMATE. Cheap land; conclusion does not depend on it.
    hard_psf=200,          # ESTIMATE. RLB does not cover Detroit; below Chicago and Minneapolis.
    parking_ratio=1.00,    # ESTIMATE. Surface lot, one space per unit.
    parking_cost=8_000,    # VERIFIED. City of Detroit COO memo, July 2025: $8,000 per surface space.
    approval_months=6,     # ESTIMATE.
    construction_months=16,  # ESTIMATE. Low-rise wood frame.
    loan_rate=0.080,       # VERIFIED_RANGE. Same in every city.
    soft_pct=0.20,         # ESTIMATE. Same in every city.
    rent=1_360,            # VERIFIED. Yardi Matrix Detroit average asking rent, June 2026: $1,363.
    vacancy=0.060,         # DERIVED. Yardi Matrix stabilized occupancy 94.4%, June 2026.
    other_income=0.03,     # ESTIMATE. Same in every city.
    opex_per_unit=7_000,   # ESTIMATE. Excludes property tax.
    tax_rate=0.04109,      # DERIVED. 82.18 mills (2025, non-homestead) x 50% assessment ratio.
    cap=0.070,             # VERIFIED_RANGE. Class A new construction 6.5% to 7.5%.
    spread=0.0125,         # ESTIMATE. Same in every city.
    iz_share=0.0,          # VERIFIED. Detroit's ordinance applies only to subsidized projects.
    iz_rent=0,
)

NEZ_MILLS_2026 = 27.07     # Michigan Treasury: NEZ "new facility" non-PRE rate, 2026.
DETROIT_MILLS = 82.18      # Non-homestead total, 2025.
ASSESSMENT_RATIO = 0.50    # Michigan assesses at 50% of true cash value.

# ---------------------------------------------------------------- engine
W_NRSF = sum(share * sf for share, sf in MIX.values())


def run(**over):
    p = {**BASE, **over}
    nrsf = UNITS * W_NRSF
    gsf = nrsf / EFFICIENCY
    hard = gsf * p["hard_psf"]
    parking = UNITS * p["parking_ratio"] * p["parking_cost"]
    soft = (p["land"] + hard + parking) * p["soft_pct"]
    approval_carry = p["land"] * p["loan_rate"] * p["approval_months"] / 12
    construction_carry = (hard + parking + soft) * 0.5 * p["loan_rate"] * p["construction_months"] / 12
    tdc = p["land"] + hard + parking + soft + approval_carry + construction_carry

    iz_units = round(UNITS * p["iz_share"])
    gpr = (UNITS - iz_units) * p["rent"] * 12 + iz_units * p["iz_rent"] * 12
    other = gpr * p["other_income"]
    vac = (gpr + other) * p["vacancy"]
    egi = gpr + other - vac
    opex = p["opex_per_unit"] * UNITS
    # Tax = rate x value, value = NOI / cap  ->  NOI = (EGI - opex) / (1 + rate / cap)
    noi = (egi - opex) / (1 + p["tax_rate"] / p["cap"])
    tax = noi / p["cap"] * p["tax_rate"]
    value = noi / p["cap"]
    roc = noi / tdc
    need = p["cap"] + p["spread"]
    return dict(p=p, nrsf=nrsf, gsf=gsf, hard=hard, parking=parking, soft=soft,
                approval_carry=approval_carry, construction_carry=construction_carry,
                tdc=tdc, gpr=gpr, other=other, vac=vac, egi=egi, opex=opex, tax=tax,
                noi=noi, value=value, roc=roc, need=need)


def solve(var, lo, hi, **over):
    """Bisection: value of `var` at which return on cost equals the requirement."""
    def f(x):
        r = run(**{**over, var: x})
        return r["roc"] - r["need"]
    flo = f(lo)
    if flo * f(hi) > 0:
        raise ValueError(f"no breakeven for {var} in [{lo}, {hi}]")
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = f(mid)
        if fm * flo > 0:
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def residual_land(**over):
    """Highest land price at which the building still earns its requirement.
    Total cost is linear in land and NOI does not depend on land, so solve directly."""
    r0, r1 = run(**{**over, "land": 0}), run(**{**over, "land": 1})
    per_dollar = r1["tdc"] - r0["tdc"]
    return (r0["noi"] / r0["need"] - r0["tdc"]) / per_dollar


# ---------------------------------------------------------------- scenarios
ZONING = dict(approval_months=2, parking_ratio=0.0, land=BASE["land"] * 2 / 3)
NEZ_RATE = NEZ_MILLS_2026 / 1000 * ASSESSMENT_RATIO   # 1.35% (land portion ignored; it is small)


def money(x):
    return f"-${-x:,.0f}" if x < 0 else f"${x:,.0f}"


if __name__ == "__main__":
    b = run()
    print("R-03 DETROIT · base case")
    print(f"  Rentable SF {b['nrsf']:,.0f} · gross SF {b['gsf']:,.0f}")
    for k in ["hard", "parking", "soft", "approval_carry", "construction_carry", "tdc"]:
        print(f"  {k:<20}{money(b[k]):>14}")
    print(f"  per unit            {money(b['tdc']/UNITS):>14}")
    for k in ["gpr", "other", "vac", "egi", "opex", "tax", "noi", "value"]:
        print(f"  {k:<20}{money(b[k]):>14}")
    print(f"  value per unit      {money(b['value']/UNITS):>14}")
    print(f"  value - cost        {money(b['value']-b['tdc']):>14}  ({(b['value']/b['tdc']-1):+.0%})")
    print(f"  earns {b['roc']:.2%}  needs {b['need']:.2%}  gap {(b['need']-b['roc'])*100:.2f} pts")
    print(f"  value / cost        {b['value']/b['tdc']:.0%}")

    print("\nLevers, one at a time")
    levers = [
        ("Approval 6 -> 2 months", dict(approval_months=2)),
        ("No parking", dict(parking_ratio=0.0)),
        ("Upzoning (land per unit down one-third)", dict(land=BASE["land"] * 2 / 3)),
        ("Free land", dict(land=0)),
        ("Construction 16 -> 12 months", dict(construction_months=12)),
        ("Construction loan 8.0% -> 6.5%", dict(loan_rate=0.065)),
        ("Hard cost $200 -> $170/SF", dict(hard_psf=170)),
        ("NEZ abatement (27.07 mills)", dict(tax_rate=NEZ_RATE)),
        ("Property tax abated", dict(tax_rate=0.0)),
    ]
    for name, o in levers:
        r = run(**o)
        print(f"  {name:<42}{r['roc']:.2%}  {(r['roc']-b['roc'])*100:+.2f}")
    z = run(**ZONING)
    print(f"  {'Full zoning package':<42}{z['roc']:.2%}  {(z['roc']-b['roc'])*100:+.2f}"
          f"  closes {(z['roc']-b['roc'])/(b['need']-b['roc']):.0%} of gap")
    zn = run(**ZONING, tax_rate=NEZ_RATE)
    print(f"  {'Zoning + NEZ':<42}{zn['roc']:.2%}")
    zt = run(**ZONING, tax_rate=0.0)
    print(f"  {'Zoning + no property tax':<42}{zt['roc']:.2%}")

    print("\nBreakevens (to reach required return)")
    for name, var, lo, hi, o in [
        ("Rent", "rent", 500, 8000, {}),
        ("Rent with NEZ", "rent", 500, 8000, dict(tax_rate=NEZ_RATE)),
        ("Rent with zoning + NEZ", "rent", 500, 8000, {**ZONING, "tax_rate": NEZ_RATE}),
        ("Rent with no property tax", "rent", 500, 8000, dict(tax_rate=0.0)),
        ("Hard cost $/SF", "hard_psf", 0, 500, {}),
        ("Hard cost $/SF with NEZ", "hard_psf", 0, 500, dict(tax_rate=NEZ_RATE)),
    ]:
        x = solve(var, lo, hi, **o)
        base = BASE[var]
        print(f"  {name:<28}{x:>10,.0f}  ({x/base-1:+.0%} vs {base:,})")
    print(f"  Total cost at breakeven     {money(b['noi']/b['need'])}  ({money(b['noi']/b['need']/UNITS)}/unit)")
    print(f"  {'Residual land':<26}{money(residual_land())}")
    print(f"  {'Residual land, NEZ':<26}{money(residual_land(tax_rate=NEZ_RATE))}")

    print("\nCapital stack")
    for name, r in [("Base", b), ("NEZ", run(tax_rate=NEZ_RATE))]:
        loan = min(0.65 * r["tdc"], 0.70 * r["value"])
        print(f"  {name}: value {money(r['value'])}, cost {money(r['tdc'])}, "
              f"loan at 70% of value {money(0.70*r['value'])}, at 65% of cost {money(0.65*r['tdc'])}; "
              f"bank lends {money(loan)}, equity {money(r['tdc']-loan)} "
              f"({(r['tdc']-loan)/r['tdc']:.0%} of cost); gap per unit {money((r['tdc']-r['value'])/UNITS)}")
