---
code: R-04
city: San Francisco
title: "San Francisco: the numbers"
constraint: Cost-driven
author: Zachary Boukkouri
status: Draft
vintage: 2025–2026
model: /models/sf-model.py
---

The model building costs $27,842,450 and is worth $25,226,094 when finished. It earns 4.30% on cost against a 6.00% requirement, a gap of 1.70 points. Free land closes 36% of that gap. The regulatory changes that can be priced close 26%. A 20% cut in hard cost closes 51%. A stricter local version of the building earns 3.81% to 4.29%.

Every table on this page is printed by [sf-model.py](/models/sf-model.py). Policies are described as they stood on December 26, 2026.

## 1. The building

| Item | Value |
|---|---|
| Units | 40 |
| Mix | 10 studios (484 SF), 22 one-beds (697 SF), 8 two-beds (996 SF) |
| Rentable area | 28,142 SF |
| Efficiency | 80% |
| Gross building area | 35,178 SF |
| Construction | Five-story wood frame |
| Parking | 10 at-grade spaces |
| Affordable set-aside | 5% on site, 2 units at $1,900/month |
| Market units | 38 at $4,250/month |

This is the **standard case**. It uses the same engine as the other reports so cities can be compared. Section 5 is the **local case**, built from San Francisco's own cost categories.

## 2. What it costs

| Line | Basis | Amount |
|---|---|---|
| Land | $68,000/unit | $2,720,000 |
| Building hard cost | $509/SF × 35,178 SF | $17,905,348 |
| Parking | 10 × $90,000 | $900,000 |
| Soft cost | 20% of land + hard + parking | $4,305,070 |
| Approval carry | Land only, 9 months at 8.0% | $163,200 |
| Construction carry | Half of hard + parking + soft, 24 months at 8.0% | $1,848,833 |
| **Total development cost** |  | **$27,842,450 ($696,061/unit)** |

## 3. What it earns

| Line | Basis | Amount |
|---|---|---|
| Gross potential rent | 38 market + 2 affordable units | $1,983,600 |
| Other income | 3% of rent | $59,508 |
| Vacancy and credit loss | 5% of rent + other | −$102,155 |
| **Effective gross income** |  | **$1,940,953** |
| Operating expenses | $11,000/unit, excludes tax | −$440,000 |
| Property tax | 1.20% of value, solved with value | −$302,713 |
| **Net operating income** |  | **$1,198,239** |
| Value at a 4.75% cap rate |  | $25,226,094 ($630,652/unit) |
| **Return on cost** | Net operating income ÷ total cost | **4.30%** |

## 4. Three different gaps

| Measure | Amount | Per unit | What it says |
|---|---|---|---|
| Value shortfall | $2,616,356 | $65,409 | Cost minus finished value. Paying only this leaves the builder with zero profit. |
| Profit and risk margin | $5,255,436 | $131,386 | What a 6.00% yield requires on top of breaking even. |
| **Subsidy to reach 6.00%** | **$7,871,793** | **$196,795** | The two lines above, added. |

The first number is often quoted as "the gap." It understates the problem. A builder who only breaks even has taken two to three years of risk for nothing.

**Why 6%.** Buyers of finished San Francisco apartments accept about 4.75%, with tenants already paying. A builder takes on cost overruns, delays and an unknown rental market, and needs more. The 1.25-point cushion is The Setback's assumption in every city. The Controller's 2026 study uses the same 6.00% (p. 12) but does not explain how it was set.

A yield on cost ignores borrowing and time. The cash flow below adds both. It assumes a sale at month 39, a 60% construction loan at 8%, a 4% transfer tax, 1% selling costs and no rent growth. IRR is the yearly return on the cash invested.

| Case | Yield on cost | Unleveraged IRR | Leveraged equity IRR | Profit after sale |
|---|---|---|---|---|
| As modeled | 4.30% | −3.8% | −13.4% | −$3,031,180 |
| With a $7,871,793 grant | 6.00% | 18.3% | 23.4% | $5,253,200 |

| Required yield on cost | Value above cost | Subsidy needed | Breakeven rent | Unleveraged IRR at that rent | Leveraged equity IRR at that rent |
|---|---|---|---|---|---|
| 4.75% | 0% | $2,616,356 | $4,599 | 2.2% | −2.1% |
| 5.25% | 11% | $5,018,841 | $4,990 | 8.5% | 8.6% |
| 5.50% | 16% | $6,056,278 | $5,185 | 11.5% | 13.4% |
| 5.75% | 21% | $7,003,503 | $5,381 | 14.4% | 17.9% |
| 6.00% | 26% | $7,871,793 | $5,576 | 17.3% | 22.1% |
| 6.25% | 32% | $8,670,619 | $5,771 | 20.0% | 26.1% |
| 6.50% | 37% | $9,407,997 | $5,967 | 22.7% | 30.0% |

At a 6.00% yield the investors putting in cash earn about 22% a year. Development investors are often said to want a return in the high teens or low twenties. That is a rule of thumb with no source here. By that standard 6.00% is reasonable. A lower bar of 5.75% still leaves a $7.0 million gap. Even at 5.25% the building falls $5.0 million short.

### Against the other cities

| City | Cost per unit | Value ÷ cost | Earns | Needs | Gap (points) |
|---|---|---|---|---|---|
| Washington, D.C. | $408,207 | 71% | 3.72% | 6.50% | 2.78 |
| Los Angeles | $539,660 | 67% | 3.18% | 6.00% | 2.82 |
| Detroit | $248,067 | 32% | 2.24% | 8.25% | 6.01 |
| **San Francisco, standard case** | $696,061 | 91% | 4.30% | 6.00% | 1.70 |
| San Francisco, RLB midpoint cost ($560/SF) | $754,189 | 84% | 3.97% | 6.00% | 2.03 |

D.C., Los Angeles and Detroit figures come from their published pages. The last row matters. The Los Angeles report uses the midpoint of a national cost survey, while the San Francisco standard case uses one specific building priced by the city. On the survey's midpoint San Francisco's gap widens. It is still the smallest of the four.

## 5. The local case

The standard engine leaves out some costs. The local case adds them and prices the rest from the Controller's study.

| Line | Basis | Amount | In standard case? |
|---|---|---|---|
| Land | $68,000/unit | $2,720,000 | Yes |
| Residential hard cost | $509/SF | $17,905,348 | Yes |
| Parking | 10 spaces × 350 SF × $259 | $906,500 | Yes |
| City study's uplift on hard cost | 5.9% | $1,107,039 | No |
| Other soft cost | 18.5% of hard cost, city study | $3,677,129 | Yes, at 20% |
| Impact fees | $9,309/unit | $372,358 | Inside the 20% |
| Land interest | 33 months: approval and construction | $598,400 | 9 months only |
| Construction interest | Average half drawn, 24 months | $1,917,470 | Yes |
| Lease-up | 6 months of interest, less partial rent | $880,605 | No |
| Operating reserve | 3 months of expenses | $110,000 | No |
| **Total development cost** |  | **$30,194,849 ($754,871/unit)** | $27,842,450 |
| Market rent | By unit type, section 6 | $4,115 | $4,250 |
| Net operating income |  | $1,150,258 | $1,198,239 |
| **Return on cost** |  | **3.81%** | 4.30% |
| Return on cost if the city's soft costs already include interest | Removes all three interest lines | 4.29% |  |

- **Uplift.** In the city's tables, hard cost per unit runs 5% to 6% above square footage times cost per square foot, at every height. The study does not say why. A contingency is the likely reason.
- **Interest on land.** The standard engine stops charging interest on land once construction starts. In practice it continues. This applies to every city report.
- **Possible double count.** The city's soft costs may already include some interest. The last row removes it. The honest range is 3.81% to 4.29%.
- **Still missing.** A separate developer fee, demolition, tenant relocation and unusual foundations. All would lower the return.
- **Probably too high.** Operating expenses. The city's own figures imply that 68% to 73% of rent is left after expenses. The standard case leaves 60%.

**Property tax.** California assesses a new building at market value when it is finished, then again when it is sold. Growth between sales is capped at 2% a year. Setting tax at 1.20% of value and solving both together matches a building assessed at its sale price. If the assessor used construction cost instead, the first bill would be higher, since this building costs more than it is worth.

## 6. Rent

The standard case charges every apartment the citywide average of $4,250. That average is for a 734 SF apartment. The model's average is 704 SF. Pricing each type separately is more accurate.

| Scenario | Studio | One-bed | Two-bed | Weighted (25/55/20) | Source |
|---|---|---|---|---|---|
| Conservative | $2,975 | $3,599 | $4,947 | **$3,713** | Ventana, 99 Ocean Ave, December 9, 2026 |
| Central | $3,199 | $4,105 | $5,289 | **$4,115** | Citywide average by unit type |
| Optimistic | $4,318 | $4,330 | $5,838 | **$4,629** | Quincy, 555 Bryant St, starting prices |

Ventana and Quincy are recent buildings in the city's Balboa Park and South of Market areas. These are asking prices. Quincy advertised a rent special without stating its size, so concessions are not deducted. Two buildings do not make a full survey.

| Scenario | Rent | Standard case return | Subsidy to reach 6.00% | Local case return |
|---|---|---|---|---|
| Conservative | $3,713 | 3.62% | $11,062,219 | 3.33% |
| Central | $4,115 | 4.13% | $8,671,477 | 3.81% |
| Optimistic | $4,629 | 4.79% | $5,624,127 | 4.42% |
| Citywide average, all sizes (standard case) | $4,250 | 4.30% | $7,871,793 | 3.97% |

The building misses 6.00% in every scenario.

**Why the model's rent is above the city study's:**

| Step | Rent per SF | Difference |
|---|---|---|
| Standard case: $4,250 on a 704 SF average unit | $6.04 |  |
| Same source, priced by unit type | $5.85 | −$0.19: a citywide average for a 734 SF unit was applied to smaller units |
| Same source, for an 825 SF unit like the city's | $5.59 | −$0.26: smaller units rent for more per SF |
| City study, 5-story prototype | $5.22 | −$0.37: unexplained. Timing, location, building quality and method cannot be separated |

## 7. Height

### The city's own buildings

| City prototype | Units | Hard cost/SF | Cost per unit before land | Market rent | Implied operating margin | Residual land per unit | Rent increase to reach zero |
|---|---|---|---|---|---|---|---|
| 4 stories, 13 units | 13 | $554 | $929,700 | $4,238 | 73% | −$308,000 | +50% |
| 5 stories | 45 | $509 | $729,700 | $4,299 | 70% | −$131,000 | +22% |
| 8 stories | 130 | $519 | $736,700 | $4,664 | 69% | −$96,000 | +15% |
| 13 stories | 227 | $615 | $857,700 | $5,203 | 69% | −$144,000 | +20% |
| 24 stories | 341 | $652 | $918,700 | $5,053 | 68% | −$236,000 | +35% |

Costs, rents and residual land values are from the Controller's 2026 study (pp. 5, 9 to 12), with no affordable units required. The operating margin and the last column are derived from them. Residual land value is the most a builder could pay for the site and still earn 6.00%. A negative number means the project fails on free land.

### Controlled comparison: same building, same land per home

| Height | Hard cost | Rent | Return, same rent | Return, height premium |
|---|---|---|---|---|
| 5 stories | $509/SF | $4,250 | 4.30% | 4.30% |
| 8 stories | $519/SF | $4,611 | 4.23% | 4.69% |
| 13 stories | $615/SF | $5,144 | 3.67% | 4.64% |
| 24 stories | $652/SF | $4,995 | 3.49% | 4.26% |

This isolates construction cost and rent. It hides the main benefit of density, because each home carries the same land cost at every height.

### Fixed site: same land, more homes

One hypothetical 25,000 SF site at a fixed price of $5,372,000, which is $68,000 per home at five stories. Floor sizes follow the city's prototypes. The city's costs, rents and operating margins are used throughout.

| Height | Homes on the site | Land per home | Return, free land | Return, fixed land price | Residual land, whole site | Return, 2026 rent update | Residual land, 2026 rent update |
|---|---|---|---|---|---|---|---|
| 5 stories | 79 | $68,000 | 4.92% | 4.50% | −$10,349,000 | 4.83% | −$6,906,252 |
| 8 stories | 128 | $41,969 | 5.22% | 4.94% | −$12,288,000 | 5.30% | −$6,318,560 |
| 13 stories | 208 | $25,827 | 4.99% | 4.85% | −$29,952,000 | 5.20% | −$19,146,425 |
| 24 stories | 341 | $15,754 | 4.46% | 4.38% | −$80,476,000 | 4.70% | −$63,530,548 |

The last two columns raise the study's rents by 7.3%, the difference between its five-story rent and the current citywide average for the same size of apartment.

The same site with the local case's method:

| Height | Homes on the site | Construction | Cost per home | Return, free land | Return, fixed land price | Residual land, whole site | Residual land per home |
|---|---|---|---|---|---|---|---|
| 5 stories | 79 | 24 months | $862,611 | 4.28% | 3.86% | −$13,824,759 | −$174,997 |
| 8 stories | 128 | 24 months | $846,698 | 4.64% | 4.35% | −$18,035,230 | −$140,900 |
| 13 stories | 208 | 30 months | $994,939 | 4.37% | 4.22% | −$40,232,283 | −$193,424 |
| 24 stories | 341 | 36 months | $1,113,480 | 3.71% | 3.64% | −$97,982,066 | −$287,337 |

What the tests show:

1. **Density helps from five stories to eight.** The return rises 0.4 to 0.5 points on a fixed site.
2. **Returns stop improving at about eight stories.** The city prices eight stories as Type III construction at $519 per square foot. Thirteen stories needs Type I, concrete and steel, at $615. The added cost cancels the savings on land.
3. **No height clears 6.00%, even on free land.** Because each home loses money, more homes mean a larger total loss.
4. **Eight stories is closest.** On the city's figures it needs rents 15% above the study's level on free land. Updated rents cover about half of that.
5. **Very small buildings do worst.** The 13-unit prototype falls $308,000 per home short.

Construction times and leasing speed are estimates. A real site would add setbacks, height limits and lot shape.

## 8. Why construction costs so much

### San Francisco against Los Angeles

The $509 used here and the $355 in the Los Angeles report are not equivalent. One is a specific five-story building priced for the city. The other is the middle of a wide survey range for all multifamily buildings. The table compares like with like.

| Comparison | Los Angeles | San Francisco | SF premium | SF model at LA-equivalent cost | Return on cost |
|---|---|---|---|---|---|
| RLB range midpoints, Q1 2026 | $355 | $560 | 58% | $323/SF | 6.19% |
| RLB cost index, January 2026 | 30,100 | 37,803 | 26% | $405/SF | 5.18% |
| RAND, total cost against Texas | 2.5× | 3.0× (Bay Area) | 20% | $424/SF | 5.00% |

The index and RAND rows are the best available and agree closely. The survey midpoints give a much larger premium, but they average buildings of very different types. The working estimate is a 20% to 26% premium over Los Angeles, which would lift the return to about 5.0% to 5.2%.

### What is behind the premium

| Driver | Evidence | Mostly place or policy? |
|---|---|---|
| Labor cost and shortage | Interviews tie shortages to rising costs. One respondent put lost productivity at 10% to 20% of labor cost. (Terner 2018, pp. 6 to 7) | Both. Wages follow living costs, which follow housing scarcity |
| Prevailing wage | Raises cost where it applies, mainly publicly funded projects. (Terner 2018, p. 6; RAND 2025) | Policy. Generally not required on a private market-rate building like this one |
| Approval and construction time | Against Texas, California projects average 15 more months before construction and seven more during it. (RAND 2025) | Mostly policy |
| Permitting risk | Interviewees named it the most significant driver. (Terner 2018, p. 2) The study predates recent reforms | Policy |
| Local contracting goals | A goal of at least 50% small local contractors, against 25% for the state. (Terner 2018, p. 7) | Policy. Private projects are affected less |
| Impact fees | $18,900 per home in San Francisco before the August 2026 cut. (Controller 2026, p. 12) California averages about $29,000, Texas less than $1,000. (RAND 2025) | Policy |
| Design and code requirements | More expensive materials and systems than in other cities. (Terner 2018, p. 5) | Policy |
| Difficult sites | Mission Bay foundations, hills in Potrero and Bayview. (Terner 2018, p. 5) | Place |
| Materials | Named as a cause of growth statewide. Lumber and concrete trade in wide markets, so they explain little of a gap between two California cities | Neither |
| Seismic | RAND names seismic standards as a regional driver. No cost figure found. Los Angeles also builds for earthquakes, so this is unlikely to explain much of the gap between the two | Place |
| Insurance, contractor overhead, limited bidding | No San Francisco figure found | Unknown |
| Demolition and site preparation | Not itemized in the city study | Unknown |

[RAND](https://www.rand.org/news/press/2025/04/cost-to-build-multifamily-housing-in-california-more.html) attributes most of the statewide gap with Texas to policy, mainly long approvals and prescriptive building requirements. It gives no split for San Francisco alone, and no source gives a reliable percentage for each driver. None is assigned here.

## 9. Levers

One at a time, from the standard case:

| Lever | Mechanism | Return on cost | Change | Share of gap |
|---|---|---|---|---|
| Approval 9 → 2 months | Process | 4.32% | +0.02 | 1% |
| No affordable set-aside | Regulation | 4.46% | +0.16 | 9% |
| Impact fees to zero | Regulation | 4.37% | +0.06 | 4% |
| 50% more homes on the same site | Regulation, if land price holds | 4.49% | +0.19 | 11% |
| **Modeled regulatory package** (all four) |  | 4.74% | +0.44 | 26% |
| No parking | Developer choice. No minimum since 2019 | 4.49% | +0.19 | 11% |
| Free land | Physical scarcity and past zoning | 4.92% | +0.61 | 36% |
| Hard cost down 10% | Mixed | 4.69% | +0.39 | 23% |
| Hard cost down 20% | Mixed | 5.16% | +0.86 | 51% |
| Construction 24 → 18 months | Mixed | 4.38% | +0.07 | 4% |
| Construction loan 8.0% → 6.5% | Capital markets | 4.36% | +0.06 | 3% |

Added together, in order:

| Step | Return on cost | Gap closed |
|---|---|---|
| Base | 4.30% | 0% |
| + Approval in 2 months | 4.32% | 1% |
| + No set-aside | 4.48% | 11% |
| + No impact fees | 4.55% | 14% |
| + 50% more homes (full package) | 4.74% | 26% |
| + No parking (developer choice) | 4.96% | 39% |
| + Hard cost down 10% | 5.47% | 69% |
| + Hard cost down 20% in total | 6.09% | 105% |

How to read the modeled regulatory package:

- **It is a floor.** It holds only the rules that can be priced. Codes, contracting rules, permit risk and the long effect of tight zoning on wages and land are left out. The 26% is not the total effect of regulation.
- **It leaves out parking.** San Francisco ended parking minimums citywide in January 2019 ([Ordinance 311-18](https://sfbos.org/sites/default/files/o0311-18.pdf)). Builders who include parking choose to.
- **Its parts are different things.** Approval time, set-asides, fees and density work in different ways, so each is also listed alone.

**The land assumption.** The package assumes 50% more homes on a site whose price stays put, which cuts land per home by a third. Other densities:

| Homes on the same site | Land per home | Return on cost | Share of gap | Package return |
|---|---|---|---|---|
| 1× | $68,000 | 4.30% | 0% | 4.55% |
| 1.25× | $54,400 | 4.41% | 6% | 4.66% |
| 1.5× | $45,333 | 4.49% | 11% | 4.74% |
| 2× | $34,000 | 4.59% | 17% | 4.84% |
| 3× | $22,667 | 4.69% | 23% | 4.95% |

This is the generous version. When a site is allowed to hold more homes, its owner can ask for more, and part of the savings goes to the seller.

**Fees.** The 67% cut took effect August 22, 2026. The current fee is estimated at $9,309 per home, assuming the study's $18,900 is all covered by the cut and already reflected the earlier 33% reduction. Some of it may be school or utility charges that were not cut.

## 10. Rule changes against rent

|  | Rent a year ago ($3,583) | Current rent ($4,250) | Effect of rent |
|---|---|---|---|
| Earlier rules | 3.14% | 3.89% | +0.74 |
| Current rules | 3.45% | 4.30% | +0.85 |
| Effect of rules | +0.31 | +0.41 |  |

"Earlier rules" means a 25-month approval, a 15% set-aside and fees before the August cut. The effect of rent is roughly twice the effect of the rules in either order. This is a model comparison. It says nothing about what caused real projects to start or stop. The 25-month figure is a [Berkeley Law median](https://www.spur.org/sites/default/files/2021-02/presentation_by_oneill.pdf) for older projects and covers planning approval only.

## 11. Policy status, December 26, 2026

| Policy | Status | Details |
|---|---|---|
| Parking minimums ended | **In effect** since January 2019 | [Ordinance 311-18](https://sfbos.org/sites/default/files/o0311-18.pdf) |
| Family Zoning Plan | **Enacted** December 2025 | Changes rules on 92,721 parcels. [Controller, October 2025, p. 19](https://newspack-missionlocal.s3.amazonaws.com/mission/wp-content/uploads/2025/10/250700_economic_impact_final.pdf) |
| Set-aside cut to 5% | **In effect** since August 22, 2026 | Projects of 25 or more homes. Smaller projects are exempt. The Mission requires 8% on site. Off-site and fee options are 10%, or 15% in listed areas. Approved projects without a first construction document can apply for the new rates. [SF Planning](https://sfplanning.org/project/inclusionary-affordable-housing-program), [overview](https://sfplanning.org/sites/default/files/documents/legis/Inclusionary-Affordable-Housing-and-Development-Impact-Fee-Changes-Overview.pdf), [Reuben, Junius & Rose](https://www.reubenlaw.com/san-franciscos-new-inclusionary-housing-rate-and-impact-fee-reductions/). No expiration date found |
| Impact fees cut 67% | **In effect** since August 22, 2026 | Planning Code Article 4 fees, excluding the affordable housing fee. [SF Planning](https://sfplanning.org/project/development-impact-fees) |
| Fee exemption for Housing Choice projects | **Passed by the Board** December 15, 2026. Signature not confirmed | Runs through January 31, 2031, per a [meeting summary](https://citizenportal.ai/articles/13120476/california/san-francisco-city-and-county/supervisors-approve-transfer-tax-cuts-and-housing-choice-fee-exemptions). Not modeled |
| Transfer tax cut (BUILD Act) | **Enacted** December 18, 2026. **Effective** March 1, 2027 | 5.5% to 3.5% from $10 million, 6% to 4% from $25 million. [Mayor's Office](https://www.sf.gov/news-mayor-lurie-signs-build-act-unlocking-potential-for-thousands-of-new-homes) |
| First-sale exemption for new buildings of three or more homes | **Proposed** | The mayor expects an amendment in the coming weeks. [Mayor's Office](https://www.sf.gov/news-mayor-lurie-signs-build-act-unlocking-potential-for-thousands-of-new-homes). A wage condition on larger projects is under discussion. [Mission Local](https://missionlocal.org/2026/12/san-francisco-real-estate-transfer-tax-cut-development-vote/). Some press reports describe it as passed |
| Property tax waiver for market-rate apartments | **Hypothetical** | Not available under current law. See section 13 |

## 12. Transfer tax

The tax is paid when the building sells. It lowers the sale proceeds. It does not change rent, cost or yield, and a builder who holds the building does not pay it at completion. It is modeled in the cash flow for that reason.

| Case | Tax on this sale | Sale proceeds after tax and 1% costs | Profit, no subsidy | Leveraged IRR if subsidized to 6.00% |
|---|---|---|---|---|
| Today, 6% (through February 28, 2027) | $1,513,566 | $23,460,268 | −$3,535,702 | 21.5% |
| From March 1, 2027, 4% (enacted) | $1,009,044 | $23,964,789 | −$3,031,180 | 23.4% |
| First sale exempt (proposed) | $0 | $24,973,833 | −$2,022,137 | 27.1% |

The Controller projects 1,420 new apartments by 2046 from the enacted version, and 2,170 with the first-sale exemption added. ([December 2026 report, p. 7](https://media.api.sf.gov/documents/260178_economic_impact_final_QhVi8b9.pdf))

The model building sits just above the $25 million line. A sale just below it would pay 3.5% from March.

## 13. Property tax relief

**What the law allows.** All property in California is taxable unless the state constitution provides otherwise. The Board of Equalization states that every real property exemption [needs a constitutional basis](https://boe.ca.gov/meetings/pdf/2022/083122-BWG-PT-Abate-IV.pdf). The welfare exemption covers qualifying affordable housing with nonprofit involvement. Ordinary market-rate rentals have no such basis. A direct waiver would require a constitutional amendment approved by California voters.

**What already exists.** Downtown, a financing district [returns the city's 64.59% share](https://media.api.sf.gov/documents/Downtown_Revitalization_Financing_Plan_Final_021226.pdf) (p. 13) of new property tax for up to 30 years (pp. 9 to 10). It covers offices turned into housing, and new housing that replaces a commercial building (p. 2). Extending it to ordinary new housing citywide would likely require state legislation.

**Who would lose the money.** The base 1% levy on this building is about $252,261 a year.

| Recipient | Share | Per year |
|---|---|---|
| City General Fund | 55.59% | $140,227 |
| City special funds | 9.00% | $22,703 |
| State-directed education fund (ERAF) | 25.33% | $63,898 |
| San Francisco Unified School District | 7.70% | $19,421 |
| City College, BART, air district, county education office | 2.38% | $6,011 |

Shares are from the downtown plan, Table 1, p. 14. The remaining $50,452 or so pays voter-approved debt. Waiving it would shift that cost to other property owners.

**What different abatements are worth.** A temporary tax break is worth less than a permanent one, so it cannot be counted as permanent income. Here each break is valued as a stream of savings growing 2% a year. The builder discounts it at 8%. The public cost uses 4%.

| Abatement | First-year tax waived | Worth to the builder today (8%) | Share of subsidy covered | Return on cost after that value | Cost to government today (4%) | Cost per home |
|---|---|---|---|---|---|---|
| 10 years, full | $302,713 | $2,196,536 | 28% | 4.67% | $2,671,308 | $66,783 |
| 15 years, full | $302,713 | $2,904,665 | 37% | 4.80% | $3,824,585 | $95,615 |
| 20 years, full | $302,713 | $3,436,766 | 44% | 4.91% | $4,871,154 | $121,779 |
| 15 years, half | $151,357 | $1,452,332 | 18% | 4.54% | $1,912,292 | $47,807 |
| 30 years, city share only | $162,931 | $2,226,699 | 28% | 4.68% | $3,596,888 | $89,922 |
| Permanent, full | $302,713 | $5,045,219 | 64% | 5.26% | $15,135,656 | $378,391 |

No abatement closes the gap alone. The public cost is large only if the building would have been built anyway. If it would not, the city gives up tax it was never going to collect.

| Share of aided homes that would have been built anyway | Cost per additional home, 15-year abatement | Cost per additional home, grant |
|---|---|---|
| 0% | $95,615 | $196,795 |
| 25% | $127,486 | $262,393 |
| 50% | $191,229 | $393,590 |

Nobody knows the real share of projects that would proceed without help. As rents rise it goes up, and so does the waste. An abatement that shuts off when rents pass a set level would limit that.

## 14. Loans

**The fund.** The San Francisco Housing Catalyst Fund was announced December 10, 2026 at $240 million, managed by the Housing Accelerator Fund.

| Item | What is known |
|---|---|
| OpenAI | Up to $100 million, in loans. [OpenAI](https://openai.com/index/investing-in-san-francisco-housing/) |
| Anthropic | $100 million reported. Form not confirmed in a primary source |
| Others | Crankstart, Rippleworks and individual donors, about $40 million together. Press reports |
| Eligible projects | Approved and stalled. Affordable, mixed-income and market-rate. [OpenAI](https://openai.com/index/investing-in-san-francisco-housing/). At least 20% is reserved for affordable housing, per [press coverage of the announcement](https://enrichvestment.com/openai-anthropic-240m-fund-stalled-housing-projects/) |
| Interest rate, length, repayment | Not published |
| Deployed | None confirmed. A first loan of $30 million is planned for 100 affordable senior homes on Treasure Island |
| Goal | Up to 2,500 homes, per press coverage |

**What a loan is worth.** A loan has to be repaid. Its value to a project is the interest saved. The terms below are hypothetical.

| Per home, $100,000 lent at 3% for 5 years | Replacing 8% debt | Replacing 12% money |
|---|---|---|
| Interest saved each year | $5,000 | $9,000 |
| Value of the savings today (8%) | $19,964 | $35,934 |
| Share of the subsidy gap closed | 10% | 18% |
| Gap left | $176,831 | $160,860 |

A $100,000 loan is worth $20,000 to $36,000. The rest of the money has to be paid back.

**How far the money goes.** Loans come back and can be lent again. This assumes five-year loans and 2% losses each round. "Supported" means a home has one of these loans. It does not mean the loan alone made it possible.

| Loan per home | One round | Two rounds (about 10 years) | Three rounds (about 15 years) |
|---|---|---|---|
| $96,000 (implied by the fund's 2,500-home goal) | 2,500 | 4,950 | 7,351 |
| $200,000 | 1,200 | 2,376 | 3,528 |
| $300,000 (the first loan: $30M for 100 homes) | 800 | 1,584 | 2,352 |

**All the tools together:**

| Tool | Public or fund money per home | Closes how much of the $196,795 gap | Money comes back? |
|---|---|---|---|
| Upfront grant | $196,795 | 100% | No |
| 15-year full abatement | $95,615 in forgone tax | 37% | No. Taxes resume in year 16 |
| $100,000 loan at 3% for 5 years, replacing 8% debt | $100,000 lent | 10% | Yes, if repaid |
| Same loan, replacing 12% money | $100,000 lent | 18% | Yes, if repaid |

## 15. Breakevens and sensitivity

| Variable | Needed for 6.00% | Standard case |
|---|---|---|
| Market rent | $5,576 (+31%) | $4,250 |
| Market rent, after regulatory package | $5,129 (+21%) | $4,250 |
| Market rent, free land | $4,991 (+17%) | $4,250 |
| Market rent, local case | $5,945 (+44%) | $4,115 (local) |
| Hard cost per SF | $336 (−34%) | $509 |
| Hard cost per SF, after regulatory package | $388 (−24%) | $509 |
| Total cost | $19,970,658 ($499,266/unit) | $27,842,450 |
| Land price | −$3,449,116 | $2,720,000 |
| Land price, after regulatory package | −$2,655,618 | $2,720,000 |

| Change | Earns | Needs | Breakeven rent |
|---|---|---|---|
| Standard case | 4.30% | 6.00% | $5,576 |
| Operating expenses $8,000/unit | 4.65% | 6.00% | $5,307 |
| Cap rate 4.25% | 4.20% | 5.50% | $5,287 |
| Cap rate 5.25% | 4.39% | 6.50% | $5,869 |
| Hard cost $560/SF | 3.97% | 6.00% | $5,968 |
| Land $4,500,000 | 3.98% | 6.00% | $5,959 |
| Approval 25 months | 4.26% | 6.00% | $5,625 |

No single change reaches the requirement.

**How long rent growth alone would take.** Years until the standard case earns 6.00%:

| Annual rent growth | All costs flat | Development cost up 3% a year, expenses and affordable rents fixed | Development cost, expenses and affordable rents all up 3% a year |
|---|---|---|---|
| 5% | 5.6 | 11.7 | 14.1 |
| 18.7% (last 12 months) | 1.6 | 1.9 | 1.9 |

The two right-hand columns differ on one point. The first holds operating expenses at $11,000 per home and affordable rents at $1,900, which is generous over a decade. The second raises both by 3% a year along with development cost. This is arithmetic on assumed growth rates. It is not a forecast, and 18.7% is one boom year.

## 16. Supply data

| Term | Meaning | 2025 |
|---|---|---|
| Authorized | Permit issued to build. Net of losses | 1,900 |
| Completed, new construction | Certified for occupancy | 2,406 |
| Net change | Completions plus alterations, minus demolitions | 2,669 |
| Demolished | Homes torn down | 6. The ten-year average is 85, with a high of 352 in 2020 |

Source: [2025 Housing Inventory](https://sfplanning.org/sites/default/files/resources/2026-04/2025_Housing_Inventory.pdf), pp. 1, 2, 5 and 17. Accessory units and legalized units count toward the totals.

- **2026 so far.** The city's [live dashboard](https://sfplanning.org/san-francisco-housing-dashboard) shows 545 homes completed from January 1 to December 3, 2026, and 311 after subtracting homes lost. Both count new buildings and alterations of every housing type, and may rise as records catch up. The dashboard is a different series from the Inventory. It shows 2,819 net for 2025, where the Inventory shows 2,669. The two should not be mixed, and a partial year should not be compared with a full one.
- **The pipeline.** SF Planning's [Q3 2026 report](https://sfplanning.org/project/pipeline-report), as of October 2026, counts 76,088 homes. That is 3,492 under construction, 11,147 with a building permit filed, approved or issued, 10,442 approved with no permit filed, 13,222 under review, and 37,775 in the remaining phases of 14 major developments. The city's listed stages add up to 76,078, ten short of its total. The city does not publish why each project is waiting, so the pipeline is not a count of financially stalled homes.
- **The state target.** San Francisco's allocation is 82,069 homes for 2023 to 2030 (p. 13). It is a planning target. The city must make room for that many homes and is judged on permits. It has no annual construction quota.

## 17. Is the constraint structural?

San Francisco looks like a city limited by its geography. The test is what happens when each constraint is removed.

| Remove this | Return | Clears 6.00%? |
|---|---|---|
| Land cost | 4.92% | No |
| The regulatory costs that can be priced | 4.74% | No |
| Both, with free land | 5.18% | No |
| Hard cost, down 20% | 5.16% | No |
| Regulatory costs, and hard cost down 20% | 5.76% | No, but close |

**The case for structural.** Vacant land is scarce, most sites have something on them, and towers cost much more per square foot. All true. But free land does not make the building work, and the best-performing height is a mid-size building the city has room for.

**The case for regulatory.** This is the strongest counterargument. San Francisco kept much of the city to small buildings for decades. Small buildings are the least efficient to build. Scarcity raised living costs, which raised wages. Permit risk and contracting rules added more. On this view, high cost is what regulation left behind. RAND's statewide finding supports it: most of California's cost gap with Texas traces to policy. The share cannot be measured for San Francisco here, and the test above shows that removing the rules now would not undo it quickly. The city's economist expects the 2025 rezoning to add 8,500 to 14,600 homes in 20 years.

**The finding.** The immediate constraint is cost: construction cost measured against what the finished building is worth. The causes underneath are mixed, part place and part policy. The report is labeled **Cost-driven**, the same as [Los Angeles](/reports/la/), which fails the same test.

## 18. Conventions

The standard case is identical to R-01, R-02 and R-03.

1. Soft costs are 20% of land plus hard cost plus parking.
2. Approval carry is charged on land only.
3. Construction carry is charged on half of hard plus parking plus soft over the build period.
4. Property tax and value are solved together: NOI = (EGI − opex) ÷ (1 + tax rate ÷ cap rate).
5. Value is NOI ÷ cap rate. The required return is the cap rate plus 1.25 points.

## 19. Inputs and sources

VERIFIED is a published figure read at the source. DERIVED is calculated from published figures. ESTIMATED is judgment. HYPOTHETICAL does not exist today.

| Input | Value | Status | Source |
|---|---|---|---|
| Land | $68,000/unit | DERIVED | One market-rate land sale since 2023. [Controller 2026](https://media.api.sf.gov/documents/Triennial_Economic_Feasibilty_Report_2026.final.pdf), p. 3 |
| Hard cost | $509/SF | VERIFIED | Residential area, 5 stories, 45 units. Controller 2026, p. 11. Excludes the uplift in section 5 |
| Parking ratio | 0.25/unit | VERIFIED | Controller 2026, p. 9 |
| Parking cost | $90,000/space | DERIVED | $259/SF at grade (p. 11) × 350 SF. The city's totals imply 340 to 370 SF per space |
| Uplift on hard cost | 5% to 6% | DERIVED | Controller 2026, pp. 11 to 12 |
| Soft cost, standard | 20% | ESTIMATED | Same in every city |
| Soft cost, local | 18.5% of hard | DERIVED | Controller 2026, p. 12 |
| Impact fees, now | $9,309/unit | ESTIMATED | Section 9 |
| Approval | 9 months | DERIVED | 119 days plus 144 days. [SF Standard, October 2026](https://sfstandard.com/2026/10/31/san-francisco-housing-construction-math/) |
| Construction | 24 months | ESTIMATED | 30 months at 13 stories, 36 at 24 |
| Loan rate | 8.0% | ESTIMATED | Same in every city |
| Rent, standard | $4,250 | VERIFIED | $4,252, page updated November 29, 2026. [RentCafe / Yardi](https://www.rentcafe.com/average-rent-market-trends/us/ca/san-francisco/) |
| Rent, local | $4,115 | DERIVED | Same source, by unit type |
| New-building rents | Section 6 | VERIFIED (asking) | [RentCafe recent builds](https://www.rentcafe.com/apartments-for-rent/san-francisco-ca/recent-build/) |
| Vacancy and credit loss | 5.0% | ESTIMATED | Market vacancy is 3.6%. [Matthews, Q3 2026](https://www.matthews.com/insights/san-francisco-multifamily-q3-2026) |
| Other income | 3% | ESTIMATED | Same in every city |
| Operating expenses | $11,000/unit | ESTIMATED | Likely high. Section 5 |
| Property tax rate | 1.20% | ESTIMATED | 1% base plus voter-approved debt, rounded |
| Cap rate | 4.75% | DERIVED | Market average 4.79%, rounded. [Matthews, Q3 2026](https://www.matthews.com/insights/san-francisco-multifamily-q3-2026) |
| Developer spread | 1.25 points | ESTIMATED | Same in every city |
| Set-aside | 5% | VERIFIED | [SF Planning](https://sfplanning.org/project/inclusionary-affordable-housing-program) |
| Affordable rent | $1,900 | ESTIMATED | |
| RLB cost ranges and index | Section 8 | VERIFIED | [RLB Q1 2026](https://www.rlb.com/wp-content/uploads/sites/4/2026/03/Q1-2026-QCR.pdf) |
| RAND cost ratios | 2.5× and 3.0× Texas | VERIFIED | [RAND, April 2025](https://www.rand.org/news/press/2025/04/cost-to-build-multifamily-housing-in-california-more.html) |
| Lease-up, reserves, selling costs | 6 months, 3 months, 1% | ESTIMATED | |
| Fixed site | 25,000 SF | HYPOTHETICAL | Section 7 |
| Loan terms | $100,000, 3%, 5 years | HYPOTHETICAL | Fund terms are unpublished |

Page numbers for the Controller's study follow the document text and may be off by one. Terner 2018 is the [San Francisco Construction Cost Brief](https://ternercenter.berkeley.edu/uploads/San_Francisco_Construction_Cost_Brief_-_Terner_Center_January_2018.pdf). RAND 2025 is [The High Cost of Producing Multifamily Housing in California](https://www.rand.org/pubs/research_reports/RRA3743-1.html).
