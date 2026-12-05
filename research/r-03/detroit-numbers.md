---
code: R-03
city: Detroit
title: "Detroit: the numbers"
constraint: Capital
author: Zachary Boukkouri
status: Draft
vintage: 2025–2026
model: /models/det-model.py
---

The model building costs $9,922,685 and is worth $3,168,971 on completion: 32 cents of value per dollar of cost. It earns 2.24% on cost against an 8.25% requirement, a gap of 6.01 points. The full zoning package closes 0.15 points (2%). A full property tax exemption closes 1.31 (22%). Every lever in the model, stacked, reaches 4.50%. A lender sizing to 70% of appraised value advances $2.2 million, leaving 78% of cost to equity. The constraint is the capital stack.

## 1. The building

| Item | Value |
|---|---|
| Units | 40 |
| Mix | 10 studios (484 SF), 22 one-beds (697 SF), 8 two-beds (996 SF) |
| Rentable area | 28,142 SF |
| Efficiency | 80% |
| Gross building area | 35,178 SF |
| Construction | Low-rise wood frame |
| Parking | 40 surface spaces (1.0 per unit) |
| Affordable set-aside | None. Detroit's inclusionary ordinance applies only to projects receiving city subsidy or land. |
| Market units | 40 at $1,360/month |

## 2. What it costs

| Line | Basis | Amount |
|---|---|---|
| Land | Estimate | $500,000 ($12,500/unit) |
| Building hard cost | $200/SF × 35,178 SF | $7,035,500 |
| Parking | 40 × $8,000 | $320,000 |
| Soft cost | 20% of land + hard + parking | $1,571,100 |
| Approval carry | Land only, 6 months at 8.0% | $20,000 |
| Construction carry | Average drawn balance, 16 months at 8.0% | $476,085 |
| **Total development cost** | | **$9,922,685 ($248,067/unit)** |

Hard cost is 70.9% of the total. Land is 5.0%.

Cross-check: Detroit's Housing & Revitalization Department puts the composite cost of the multifamily projects it finances at about $304,000 per unit (range $278,000 to $331,000). Those are LIHTC deals with higher soft costs. The model's $248,067 sits below that range, so the gap below is a floor.

## 3. What it earns

| Line | Basis | Amount |
|---|---|---|
| Gross potential rent | 40 × $1,360 × 12 | $652,800 |
| Other income | 3% of rent | $19,584 |
| Vacancy and credit loss | 6% of rent + other | −$40,343 |
| **Effective gross income** | | **$632,041** |
| Operating expenses | $7,000/unit, excludes tax | −$280,000 |
| Property tax | 4.109% of value, solved with value | −$130,213 |
| **Net operating income** | | **$221,828** |

Property tax is 20.6% of effective gross income and 37.0% of income after operating expenses. Per apartment it is $3,255 a year, $271 a month.

## 4. What it is worth, and what it needs

| Line | Amount |
|---|---|
| Exit cap rate | 7.00% |
| Value at completion | $3,168,971 ($79,224/unit) |
| Value minus cost | −$6,753,715 (−68%) |
| Return on cost | 2.24% |
| Required return | 8.25% (cap rate plus 1.25-point spread) |
| Gap | 6.01 points |

The required return is higher here than in D.C. (6.50%) or Los Angeles (6.00%) because Detroit buyers demand a higher cap rate. The same 1.25-point developer spread applies in every city.

### Detroit against Washington

| | Washington, D.C. | Detroit | Detroit vs D.C. |
|---|---|---|---|
| Total cost per unit | $408,207 | $248,067 | −39% |
| Market rent | $2,450 | $1,360 | −44% |
| Operating expenses as share of gross rent | 33.5% | 42.9% | +9.4 points |
| Exit cap rate | 5.25% | 7.00% | +1.75 points |
| Property tax, effective on value | 0.85% | 4.11% | +3.26 points |
| Value per $1 of NOI before tax, 1 ÷ (cap + tax) | $16.39 | $9.00 | −45% |
| Value ÷ cost | 71% | 32% | −39 points |

Cost and rent fall by similar amounts. The gap opens between rent and value. Swapping in D.C.'s parameters one at a time:

| Detroit building with | Value | Value ÷ cost | Return on cost | Required |
|---|---|---|---|---|
| Base | $3,168,971 | 32% | 2.24% | 8.25% |
| D.C. tax rate (0.85%) | $4,484,598 | 45% | 3.16% | 8.25% |
| D.C. cap rate (5.25%) | $3,761,523 | 38% | 1.99% | 6.50% |
| D.C. tax rate and cap rate | $5,771,163 | 58% | 3.05% | 6.50% |

The remaining distance to D.C.'s 71% is operating expense as a share of rent. Older Detroit multifamily listings average an 11.42% cap rate across all classes, which sets the comparable sales a new building is appraised against.

Rent growth against cost growth, to reach the $3,398 breakeven rent at 4.0% annual rent growth:

| Annual construction cost growth | Years |
|---|---|
| 0% | 23.3 |
| 2% | 47.2 |
| 3% | 94.8 |

## 5. The capital stack

Construction lenders size to the lesser of loan-to-cost and loan-to-value on the as-stabilized appraisal. Detroit's appraisal binds long before cost does.

| | Base | With NEZ |
|---|---|---|
| Total cost | $9,922,685 | $9,922,685 |
| Value at completion | $3,168,971 | $4,214,293 |
| Loan at 65% of cost | $6,449,745 | $6,449,745 |
| Loan at 70% of value | $2,218,280 | $2,950,005 |
| **Loan advanced (lesser)** | **$2,218,280** | **$2,950,005** |
| Equity required | $7,704,406 | $6,972,680 |
| Equity share of cost | 78% | 70% |
| Value shortfall per unit | $168,843 | $142,710 |
| Subsidy to reach 8.25% | $7,233,862 ($180,847/unit) | $6,346,922 ($158,673/unit) |

A conventional merchant build carries roughly 35% equity, $3.47 million on this cost. The Detroit deal needs more than twice that, invested in an asset worth less than half of it on day one.

The city's average subsidy on the multifamily projects it finances is $43,000 per unit, and those deals also carry LIHTC equity. The model building's shortfall is about four times the city's average award.

## 6. Property tax and the NEZ

| | Mills | Assessment ratio | Effective rate on value |
|---|---|---|---|
| Detroit non-homestead, 2025 | 82.18 | 50% | 4.109% |
| NEZ "new facility" non-PRE, 2026 | 27.07 | 50% | 1.354% |
| Michigan commercial/industrial state average, 2026 | 54.14 | 50% | 2.707% |

The NEZ rate is set at one-half of the prior year's state average commercial, industrial and utility rate. It applies to the building only; land stays on the ad valorem roll. The model applies the NEZ rate to the whole value, which overstates the abatement slightly (land is 5% of cost). Certificates run up to 15 years, with a phase-out in the final years. The model treats the abatement as permanent in value, which also flatters it.

Tax capitalizes into value at 1 ÷ cap rate. Each dollar of annual tax removes $14.29 of value. The base tax of $130,213 removes $1,860,186 of value.

## 7. Lever attribution

One at a time, from the 2.24% base.

| Lever | Return on cost | Change |
|---|---|---|
| Approval 6 → 2 months | 2.24% | +0.00 |
| No parking | 2.33% | +0.10 |
| No affordable set-aside | n/a | none required |
| Upzoning (land per unit down one-third) | 2.28% | +0.05 |
| Property tax at NEZ rate | 2.97% | +0.74 |
| Property tax fully abated | 3.55% | +1.31 |
| Construction 16 → 12 months | 2.26% | +0.03 |
| Hard cost at $170/SF (−15%) | 2.58% | +0.35 |
| Construction loan 8.0% → 6.5% | 2.26% | +0.02 |

Stacked, in order:

| Step | Return on cost | Gap closed |
|---|---|---|
| Base | 2.24% | 0% |
| + Approval in 2 months | 2.24% | 0% |
| + No parking | 2.33% | 2% |
| + Upzoning (full zoning package) | 2.39% | 2% |
| + NEZ abatement | 3.17% | 16% |
| Full exemption in place of NEZ | 3.79% | 26% |
| + Hard cost $170/SF | 4.42% | 36% |
| + Construction 12 months | 4.47% | 37% |
| + Construction loan 6.5% | 4.50% | 38% |

The zoning package closes 0.15 of the 6.01-point gap (2%). In D.C. and Los Angeles the same package closes about 24%. Detroit approves quickly, requires no set-aside on market-rate projects, and has cheap land, so the package has little to remove.

## 8. Breakevens

Each holds other inputs at base and solves for 8.25%.

| Variable | Needed | Base |
|---|---|---|
| Market rent | $3,398 (+150%) | $1,360 |
| Market rent with NEZ | $2,705 (+99%) | $1,360 |
| Market rent with zoning package + NEZ | $2,573 (+89%) | $1,360 |
| Market rent with no property tax | $2,364 (+74%) | $1,360 |
| Hard cost per gross SF | $37 (−81%) | $200 |
| Total cost | $2,688,824 ($67,221/unit) | $9,922,685 |

At Yardi Matrix's 4.0% forecast growth, base rent reaches $3,398 in about 23.4 years (ln 2.50 ÷ ln 1.04), holding costs flat.

Downtown Detroit's average new one-bedroom asks about $2,829 (CoStar via Apartments.com, June 2026), near the NEZ breakeven for this building. Downtown product is concrete mid- and high-rise with structured parking and costs more than the model building, so this does not mean downtown deals pencil unaided. Most large downtown and Midtown projects combine NEZ with brownfield TIF.

## 9. Land does not decide this

| Case | Residual land value |
|---|---|
| Base | −$5,284,005 |
| With NEZ | −$4,574,831 |
| After full zoning package | −$5,068,667 |

Residual land value is the most a builder could pay for the site and still earn 8.25%. It is negative in every case. Free land lifts the return only to 2.39%. The conclusion does not depend on the land estimate.

## 10. Conventions

Identical to R-01 and R-02.

1. Soft costs are 20% of land plus hard cost plus parking.
2. Approval carry is charged on land only. Nothing else has been bought.
3. Construction carry is charged on the average drawn balance, half of hard plus parking plus soft, over the build period.
4. Property tax is a percent of value, and value depends on NOI after tax. The model solves them together: NOI = (EGI − opex) ÷ (1 + tax rate ÷ cap rate).
5. Value is NOI ÷ exit cap rate. Required return is cap rate plus a 1.25-point spread.
6. Loan sizing in section 5 uses 65% loan-to-cost and 70% loan-to-value, typical bank construction terms. These do not enter the return calculation.

The Python model reproduces every number on this page: [det-model.py](/models/det-model.py).

## 11. Inputs and sources

| Input | Value | Status | Source |
|---|---|---|---|
| Land | $500,000 | ESTIMATE | Not decisive; residual land value is negative (section 9). |
| Hard cost | $200/SF | ESTIMATE | RLB does not cover Detroit. Nearest RLB markets: Chicago $220 to $490, Minneapolis $245 to $435. [RLB Q1 2026 (PDF)](https://www.rlb.com/wp-content/uploads/sites/4/2026/03/Q1-2026-QCR.pdf). City HRD cost report implies higher all-in cost. |
| Parking | 1.0/unit at $8,000 | VERIFIED (cost) | City-financed projects averaged $8,000 per surface space. [City of Detroit COO memo, July 2025 (PDF)](https://detroitmi.gov/sites/detroitmi.localhost/files/events/2025-07/COO%20Report%20-%20Housing%20Text%20Amendment%202025.07.30.pdf) |
| Soft cost | 20% | ESTIMATE | Same in every city. |
| Approval | 6 months | ESTIMATE | Market-rate project without public financing. |
| Construction | 16 months | ESTIMATE | Low-rise wood frame. |
| Construction loan rate | 8.0% | VERIFIED_RANGE | Same in every city. |
| Market rent | $1,360 | VERIFIED | Yardi Matrix Detroit average asking rent $1,363, June 2026. [Multi-Housing News](https://www.multihousingnews.com/detroit-multifamily-report-august-2026/) |
| Vacancy and credit loss | 6.0% | DERIVED | Yardi Matrix stabilized occupancy 94.4%, June 2026. [Yardi Matrix](https://www.yardimatrix.com/blog/detroit-multifamily-market-report/) |
| Other income | 3% | ESTIMATE | Same in every city. |
| Operating expenses | $7,000/unit | ESTIMATE | Excludes property tax. |
| Property tax | 4.109% of value | DERIVED | 82.18 mills non-homestead (2025) × 50% assessment ratio. [Ford School, University of Michigan](https://fordschool.umich.edu/news/2026/nothaft-commentary-detroits-high-property-taxes-are-driving-housing-affordability-crisis) |
| NEZ rate | 27.07 mills | VERIFIED | [Michigan Treasury, NEZ new facility rates, approved May 5, 2026](https://www.michigan.gov/taxes/property/exemptions/community-development/neighborhood-enterprise-zone-act/folder/memos-and-guidelines/folder/tax-rates) |
| Exit cap rate | 7.00% | VERIFIED_RANGE | Class A new construction 6.5% to 7.5%. All-class Detroit listing average is 11.42%. [LoopNet](https://www.loopnet.com/cre-explained/trends/10-best-places-to-buy-multifamily-property) |
| Developer spread | 1.25 points | ESTIMATE | Same in every city. |
| Inclusionary set-aside | 0% | VERIFIED | Applies only to subsidized projects. [City of Detroit Inclusionary Housing Report (PDF)](https://detroitmi.gov/sites/detroitmi.localhost/files/2026-07/Inclusionary%20Housing%20Report_%20FY%2024%2025%20%281%29.pdf) |

Other figures cited on this page:

- City subsidy $43,000/unit average; composite project cost $304,000/unit. [Detroit HRD, Multi & Single Family Development Cost Report, March 2025 (PDF)](https://detroitmi.gov/sites/detroitmi.localhost/files/2025-05/Multi%20%26%20Single%20Fam%20Dev%20Cost%20Report%20%282025%29.pdf)
- Yardi Matrix 2026 rent growth forecast, Detroit +4.0%. [CRE Daily](https://www.credaily.com/?p=219212)
- Downtown one-bedroom average $2,829, June 2026. [Apartments.com / CoStar](https://www.apartments.com/local-guide/downtown-detroit-detroit-mi/)
- City Club Apartments Midtown: NEZ plus brownfield plan. [Detroit LPD memo, Oct 2021 (PDF)](https://training.detroitmi.gov/sites/training.detroitmi/files/2021-10/CCA%20Midtown%20Detroit%2C%20LLC%20PA%20147.pdf)
