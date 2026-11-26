# After the Rent Cap: A Regulatory Package for Nova Scotia

**Regulatory impact analysis · Plain-language legislative summary · Drafting instructions · Scenario model · Decision summary**

[![CI](https://github.com/dexterfire23-cpu/ns-rent-cap-regulatory-analysis/actions/workflows/ci.yml/badge.svg)](https://github.com/dexterfire23-cpu/ns-rent-cap-regulatory-analysis/actions/workflows/ci.yml)

Nova Scotia's *Interim Residential Rental Increase Cap Act* limits rent increases for existing tenants to **5% a year**, and it **expires after December 31, 2027**. This project prepares the package a policy analyst would put in front of decision-makers: what the law does now, how other provinces regulate rent, what each option would cost tenants and landlords, and how the recommended option would be drafted.

![Rent paths](figures/02_rent_paths.png)

## The package

| Document | What it shows |
|---|---|
| 📑 [**Regulatory Impact Analysis**](analysis/Regulatory_Impact_Analysis.md) | Problem, objectives, legislative history, 7-province comparison, 4 options, impacts on tenants, landlords, supply and government, GBA+, consultation plan, implementation, performance measures, recommendation |
| 📘 [**Plain-Language Summary of the Act**](legislative/Plain_Language_Summary.md) | Section-by-section explanation, who is and isn't covered, worked example |
| ✍️ [**Drafting Instructions**](legislative/Drafting_Instructions.md) | Instructions to Legislative Counsel for the recommended option: guideline formula, exemptions, fixed-term reform, transition, commencement |
| 📄 [**One-Page Decision Summary**](legislative/Decision_Summary.md) | The options and trade-offs on one page |
| 🧮 [**Scenario model**](model/rent_scenarios.py) | Python model of rent paths 2025–2032 under each option, with 18-case sensitivity analysis and tests |

## Key findings

- **There is a cliff edge.** Without new legislation, existing tenancies become uncapped on January 1, 2028. In Halifax, an estimated average two-bedroom rent of **$1,821** for sitting tenants compares with **$2,058** at turnover (CMHC, 2025).
- **Nova Scotia is the outlier.** At 5%, its 2026 limit is the highest of the seven regulating provinces. All the others link increases to inflation or review them annually; Nova Scotia's is fixed in statute.
- **Fixed-term leases sit outside the cap.** A tenant whose fixed-term lease isn't renewed pays market rent at the next tenancy under every option except fixed-term reform. B.C. legislated a fix in 2017.
- **A CPI-linked guideline (2–5%)** saves a Halifax tenant who renews about **$13,500 over 2028–2032** against expiry in the base case, while holding landlords' rents constant in real terms. The range across sensitivity cases is about **−$400 to +$37,900**, depending mostly on how fast market rents grow.

**Recommendation:** a permanent CPI-linked guideline with an above-guideline route for capital costs and a new-construction exemption, plus fixed-term reform on the B.C. model (Option D). The fallback is the guideline alone, with mandatory data collection on fixed-term leases (Option C).

## Repository structure

```
├── analysis/Regulatory_Impact_Analysis.md
├── legislative/
│   ├── Plain_Language_Summary.md
│   ├── Drafting_Instructions.md
│   └── Decision_Summary.md
├── model/
│   ├── params.json            # every assumption, documented and editable
│   └── rent_scenarios.py      # scenario + sensitivity model → outputs/, figures/
├── data/                      # legislative timeline, jurisdictions, Halifax market, NS CPI (source_url on every row)
├── outputs/                   # scenario_paths.csv, scenario_summary.csv, sensitivity.csv
├── figures/
└── tests/test_model.py        # model invariants and data-source checks (run by CI)
```

## Run it

```bash
pip install -r requirements.txt
python model/rent_scenarios.py
pytest -q
```

Change any assumption in `model/params.json` (CPI, market rent growth, guideline band) and re-run.

## Skills demonstrated

Legislative analysis · Regulatory impact analysis · Plain-language writing · Drafting instructions · Jurisdictional scan · Quantitative scenario modelling with sensitivity analysis · Stakeholder and consultation planning · GBA+ · Performance measurement · Python · Automated testing (CI)

## A note on neutrality

Rent regulation is contested. This package sets out the evidence and trade-offs for all options, including expiry, and labels the recommendation as the author's professional judgment. It is an independent portfolio analysis, **not a Government of Nova Scotia document**, and not legal advice.

---

**Mfon Azebeokhai** · Policy Analyst · Dartmouth, Nova Scotia · mfonazebeokhai@gmail.com
*Other projects:* [ACGSF incentives](https://github.com/dexterfire23-cpu/acgsf-incentive-policy-analysis) · [NS farm credit scan](https://github.com/dexterfire23-cpu/ns-farm-credit-jurisdictional-scan) · [NS immigrant retention analytics](https://github.com/dexterfire23-cpu/ns-immigrant-retention-analytics)
