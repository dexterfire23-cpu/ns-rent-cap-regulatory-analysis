# Regulatory Impact Analysis: Residential Rent Increases in Nova Scotia After the Interim Cap Expires

> **Portfolio sample.** This is an independent analysis prepared to show regulatory-policy skills. It is not a Government of Nova Scotia document and does not represent any department's position. Rent regulation is contested; this analysis sets out evidence and trade-offs for decision-makers, and the recommendation is the author's professional judgment.

| | |
|---|---|
| **Prepared by** | Mfon Azebeokhai, Policy Analyst |
| **Date** | November 2026 |
| **Legislation** | *Interim Residential Rental Increase Cap Act*, S.N.S. 2021, c. 22, as amended by 2023, c. 7 and 2024, c. 12; *Residential Tenancies Act*, R.S.N.S. 1989, c. 401 |
| **Decision point** | The cap ceases to have effect after **December 31, 2027** (s. 7). Any replacement must be legislated in the 2027 sittings to avoid a gap. |

---

## 1. Problem definition

Nova Scotia has limited rent increases for existing tenants since November 2020. The limit was 2% to the end of 2023 and has been 5% since 2024. The legislation was always framed as **interim**, and it expires at the end of 2027. Three problems shape the decision:

1. **A cliff edge.** If nothing is done, every existing tenancy becomes eligible for an uncapped increase from January 1, 2028. In Halifax, the gap between what sitting tenants pay and what new tenants pay is large: an estimated **$1,821** per month (derived; see §6) against **$2,058** at turnover for a two-bedroom unit in 2025. That is a gap of about 13%.
2. **Uneven coverage.** The cap protects tenants who renew. It does not prevent a landlord from declining to renew a **fixed-term lease** and re-renting the unit at market rent. Tenant advocates call this a loophole, while landlord representatives describe it as a necessary way to recover costs.
3. **Changing inflation.** The 5% cap was set when inflation was high, and later critics noted it was above inflation. Nova Scotia's all-items CPI was 2.4–2.6% in late 2025, but rose to **5.0–5.2%** by mid-2026 because of energy prices. A fixed percentage in statute is either too loose or too tight depending on the year.

## 2. Objectives

| Objective | Indicator |
|---|---|
| Give existing tenants predictable housing costs | Annual allowable increase; variance from year to year |
| Let landlords keep pace with operating costs | Real (CPI-adjusted) rent change |
| Avoid discouraging new rental supply | Treatment of new construction; rental completions |
| Close gaps in coverage that undermine the rule | Treatment of fixed-term leases |
| Keep the rule administrable | Volume of applications to the Residential Tenancies Program; clarity |

## 3. Background and legislative history

![Jurisdictions](../figures/01_jurisdictions_2026.png)

| Date | Event |
|---|---|
| Nov 2020 | Temporary 2% cap introduced during the COVID-19 pandemic |
| 2021 | *Interim Residential Rental Increase Cap Act* (c. 22) enacted; 2% cap |
| Feb 2022 | Cap extended to Dec 31, 2023 |
| Mar 2023 | Amendment (c. 7): cap extended to end of 2025; set at 5% by regulation from Jan 1, 2024 |
| Sept 20, 2024 | Royal Assent to c. 12: 5% written into the Act for 2026 and 2027; Act expires after Dec 31, 2027 |
| Dec 31, 2027 | Scheduled expiry (s. 5 tenant applications continue to Dec 31, 2028) |

**What the Act does now (plain language):** see [`legislative/Plain_Language_Summary.md`](../legislative/Plain_Language_Summary.md).

## 4. Jurisdictional comparison (2026)

| Jurisdiction | 2026 limit | Method | Fixed-term treatment |
|---|---|---|---|
| **Nova Scotia** | **5.0%** (statutory, also 2027) | Fixed % in statute; temporary | Cap applies to a new fixed-term lease *with the same tenant*; no obligation to renew |
| New Brunswick | 3.0% (held for 2027) | Set by government; annual review; up to 9% with approval for justified capital expenditures | Not covered in this scan |
| Prince Edward Island | 2.0% | Set by Director; statutory maximum 3%, guided by inflation | Not covered in this scan |
| Quebec | 3.1% base (non-binding) | New method from 2026 tied to 3-year average Quebec CPI; tribunal fixes rent if tenant refuses | Not covered in this scan |
| Ontario | 2.1% (1.9% in 2027) | Ontario CPI, capped at 2.5%; units first occupied after Nov 15, 2018 exempt | Not covered in this scan |
| Manitoba | 1.8% | Formula in regulation: average annual Manitoba CPI | Not covered in this scan |
| British Columbia | 2.3% (2.2% in 2027) | 12-month average BC CPI | **Since Dec 2017: vacate clauses restricted; increases between fixed terms with the same tenant limited to the annual maximum** |

**Lessons:**
- Every other regulating province **ties the limit to inflation** or reviews it every year. Nova Scotia is the only one with a fixed statutory number.
- Ontario shows one way to protect new supply: **exempting newly built units** from the guideline.
- British Columbia faced the same fixed-term issue and **legislated a fix in 2017** by restricting vacate clauses. It offers a tested model.

## 5. Options

| | Option | Description |
|---|---|---|
| **A** | Let the cap expire | No limit on increases for existing tenants from 2028; general Residential Tenancies Act rules continue (notice, once per 12 months) |
| **B** | Extend the 5% cap | Amend s. 4 and s. 7 to add 2028 onward at 5% |
| **C** | Permanent CPI-linked guideline | Replace the interim Act with a permanent annual guideline in the Residential Tenancies Act: prior-year Nova Scotia CPI, **floor 2%, ceiling 5%**, published by the Director each year; landlord application for above-guideline increases for documented capital expenditures; consider an exemption for newly constructed units |
| **D** | Option C + fixed-term reform | Option C, plus: a fixed-term lease converts to month-to-month at expiry unless an exception applies (e.g., landlord or family occupancy, student housing, sublet); prescribed exceptions set out in regulations (B.C. model) |

## 6. Impact analysis

### 6.1 Tenants (quantitative, illustrative)

The model ([`model/rent_scenarios.py`](../model/rent_scenarios.py)) follows a Halifax two-bedroom tenant from 2025 to 2032.

- **Starting rent:** $1,821 is the CMHC 2024 average ($1,707), grown by CMHC's 2025 fixed-sample increase of 6.7%. **Market rent:** $2,058, the CMHC October 2025 turnover rent.
- **Base assumptions:** CPI 2.5%; market rent growth 3%; on expiry, landlords close the full gap to market at the first renewal.
- **Sensitivity:** CPI 2–4.5%; market growth 1–6%; half-gap convergence. 18 combinations in [`outputs/sensitivity.csv`](../outputs/sensitivity.csv).

![Rent paths](../figures/02_rent_paths.png)

| Option | Rent in 2032 (stays and renews) | Rent paid 2028–2032 | Saving vs. expiry | Real rent change 2027–2032 |
|---|---|---|---|---|
| A. Expiry | $2,531 | $143,272 | – | +11.4% |
| B. Extend 5% | $2,531 | $139,404 | $3,869 | +11.4% |
| C. CPI-linked | $2,271 | $129,800 | **$13,472** (~$225/month) | 0.0% |
| D. C + fixed-term reform | $2,271 | $129,800 | $13,472 | 0.0% |

**For a tenant on a fixed-term lease that is not renewed**, Options A, B and C make no difference, because the tenant pays market rent at each new tenancy. Only **Option D** changes the outcome, saving about **$2,100 over 2028–2032** in the base case, because rent is already at market by 2027 under the current rules.

**Sensitivity results:**
- The value of Options C and D depends heavily on how fast market rents grow. Over five years, the saving against expiry ranges from about **−$400 to +$37,900**.
- When the market is soft (1% growth), a guideline barely binds. In that case expiry and regulation produce similar rents, because landlords cannot charge more than the market will bear.
- Under strong market growth (6%), the guideline is worth tens of thousands of dollars to a sitting tenant.

### 6.2 Landlords

- **Option C** holds rents for sitting tenants **constant in real terms** within the 2–5% band. The 5% ceiling binds only when inflation exceeds 5%. In that case real rents fall, which is a real risk given 2026 inflation of about 5%. An above-guideline application for capital costs, and periodic review of the ceiling, mitigate this.
- **Options A and B** allow real rent growth of about **11%** by 2032 in the base case.
- **Option D** reduces landlords' flexibility to reset rents between tenants on fixed-term leases. It is the option landlord groups would likely oppose most strongly, given their stated use of fixed-term leases to recover costs. Prescribed exceptions (e.g., student and furnished short-term rentals, landlord occupancy) are essential.

### 6.3 Rental supply

- The economic literature generally finds that strict rent control can reduce rental supply and maintenance over time (e.g., Diamond, McQuade and Qian, *American Economic Review*, 2019, on San Francisco). Moderate, inflation-indexed guidelines with new-construction exemptions are designed to limit that effect.
- Ontario's exemption for units first occupied after November 15, 2018 is one model. Nova Scotia should weigh an exemption period (e.g., 10–15 years from first occupancy) against tenants' concerns about two-tier protection.
- CMHC reports that Halifax's vacancy rate rose to 2.7% in 2025. In a more balanced market, a guideline binds less often, which reduces both its benefit and its supply risk.

### 6.4 Government and administration

| | A | B | C | D |
|---|---|---|---|---|
| Legislative vehicle | None | Amend interim Act | New provisions in the Residential Tenancies Act; repeal interim Act | As C, plus fixed-term amendments and regulations |
| Annual workload | None | Low | Low: one CPI calculation and publication | Medium: disputes over exceptions |
| Residential Tenancies Program applications | Fewer cap disputes; more affordability-related evictions likely | Unchanged | Unchanged + above-guideline applications | Higher at first (exception disputes) |
| Predictability | Low (cliff) | High | High (formula) | High |

### 6.5 Equity (GBA+)

- Renters are more likely than owners to be younger, lower-income, newcomers and lone-parent households. Nova Scotia's record immigration intake (14,285 new permanent residents in 2024) adds to rental demand in Halifax.
- Fixed-term exposure is likely to fall hardest on students and newcomers, who are thought to sign fixed-term leases more often. *Lease-type data by demographic group would be needed to confirm this; the Residential Tenancies Program could collect it.*
- Small landlords with mortgages renewing at higher rates may face real cost pressure under any cap. This is a reason to keep the above-guideline application route.

## 7. Consultation plan (if proceeding)

| Stakeholder | Interest | Method |
|---|---|---|
| Tenant organizations (e.g., ACORN Nova Scotia, Dalhousie Legal Aid) | Affordability, security of tenure, fixed-term leases | Roundtables; written submissions |
| Landlord and property-management associations | Cost recovery, flexibility, supply | Roundtables; cost-data request |
| Developers and the Province's housing agency | New supply incentives | Technical working group |
| Student unions and universities | Fixed-term and student housing exceptions | Targeted session |
| Settlement agencies (e.g., ISANS) | Newcomer tenants | Targeted session |
| Residential Tenancies Program | Administrability, data | Internal working group |
| Public | All | Online survey; "What We Heard" report |

## 8. Implementation and compliance

- **Timing:** legislation in the spring 2027 sitting; regulations and the first guideline published by **August 31, 2027**. This leaves time for the four months' written notice landlords must give before an increase takes effect on January 1, 2028.
- **Transition:** increases with notice given before the new rules commence are governed by the old rules.
- **Communications:** a plain-language fact sheet and online calculator, as in B.C. and New Brunswick.
- **Compliance:** tenant applications to the Director (as under s. 5 of the current Act); publication of Director's orders (already authorized since 2024).

## 9. Performance measurement

| Indicator | Source | Frequency |
|---|---|---|
| Average rent change for sitting tenants vs. guideline | CMHC Rental Market Survey (fixed sample) | Annual |
| Gap between turnover and average rent | CMHC | Annual |
| Share of tenancies on fixed-term leases; non-renewals | Residential Tenancies Program (new data field) | Annual |
| Above-guideline applications (number, approval rate) | Residential Tenancies Program | Quarterly |
| Rental completions and starts | CMHC | Quarterly |
| Formal review of the guideline formula and ceiling | Department | Every 3 years |

## 10. Recommendation

On the evidence assembled, **Option D** best meets the stated objectives. It provides a permanent, CPI-linked guideline (2–5%) with an above-guideline route for capital costs and a time-limited exemption for new construction. It also adds fixed-term lease reform modelled on British Columbia's 2017 changes, with prescribed exceptions.

- **If** decision-makers judge the supply and stakeholder risks of fixed-term reform too high at this time, **Option C** is the minimum change that removes the 2028 cliff edge and ends the need to re-legislate a fixed percentage every two years.
- **Option C** should then be paired with **mandatory data collection** on fixed-term leases, so that the issue can be revisited with evidence.

See [`legislative/Drafting_Instructions.md`](../legislative/Drafting_Instructions.md) for how Option D would be drafted and [`legislative/Decision_Summary.md`](../legislative/Decision_Summary.md) for a one-page summary.

---

### Sources
- *Interim Residential Rental Increase Cap Act* (consolidated) and Bill 467 / 2024 c. 12: nslegislature.ca
- Government of Nova Scotia news releases (Mar 22, 2023; Sept 6, 2024); Residential Tenancies Program fact sheet (2026)
- CMHC Rental Market Report 2024 and 2025; CMHC 2026 mid-year update (via CBC and Global News)
- NS Finance and Treasury Board, CPI releases (Oct 2025–Aug 2026)
- B.C., Ontario, Manitoba, New Brunswick, P.E.I. and Quebec (TAL) official rent-increase pages; B.C. 2017 news releases on fixed-term tenancies
- All URLs: [`data/`](../data/) (`source_url` column)
