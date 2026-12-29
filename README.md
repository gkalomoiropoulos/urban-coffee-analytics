# Urban Coffee | Store Profitability & Cost Control

A business analytics case study on a fictional 30-store coffee chain, using synthetic financial data for 2024–2025.

## Executive summary

Revenue rose **1.38%** to €10.35 million in 2025, yet operating profit fell **4.35%** to €1.37 million. Operating margin declined from 13.98% to 13.19%. Operating expenses increased €164.5k, including €130.9k more payroll costs; cost growth outweighed the additional gross profit. Seven stores posted losses in at least one quarter over two years, making a targeted store-level review preferable to across-the-board cuts.

![Management dashboard showing quarterly margin, annual profit drivers and the lowest-margin stores](assets/management_dashboard.png)

## Business question

Which operating costs and stores deserve management's attention when revenue grows but profitability deteriorates?

The case examines year-on-year performance, store-level profitability, cost drivers and potential management responses. It is not a report about an actual coffee company.

## Performance analysis

| Metric | 2024 | 2025 | Change |
|---|---:|---:|---:|
| Revenue | €10,211,322 | €10,352,324 | +1.38% |
| Operating profit | €1,427,525 | €1,365,420 | −4.35% |
| Operating margin | 13.98% | 13.19% | −0.79 pp |
| Payroll | €3,822,598 | €3,953,502 | +€130,904 |

The change in profit reconciles exactly: €141,001.80 incremental revenue less €38,577.45 incremental COGS and €164,528.96 incremental operating expenses yields a €62,104.61 decline. Payroll represents about 80% of the OPEX increase, assuming the payroll field is included in OPEX, and is the first cost driver to investigate.

The weakest two-year store margin is Veria Center at 1.36%, with four loss-making quarters. Thessaloniki Aristotelous follows at 2.64%, with three loss-making quarters. The quarter-level pattern suggests seasonality, but two years is not enough to establish a robust long-term seasonal forecast.

## Recommendations

| Priority | Action | Measurement |
|---|---|---|
| 1 | Review staffing by store and high/low demand period; investigate payroll productivity before changing staffing | Payroll per order, gross profit per labor hour, customer satisfaction |
| 2 | Review the seven stores with loss-making quarters; start with Veria Center and Thessaloniki Aristotelous | Quarterly operating margin, loss-quarter recurrence |
| 3 | Pilot waste-reduction measures and investigate lease economics separately | Waste / COGS, rent efficiency, realized net savings |
| 4 | Monitor monthly or quarterly performance after interventions | Weighted operating margin and service quality |

## Data structure and reproducibility

240 store-quarter rows, 30 stores, eight quarters. The original synthetic financial table is preserved in [data](data/store_quarter_financials.csv). The [data model](docs/data_model.md) normalizes these observations into two dimension tables and a fact table, with explicit SQL primary and foreign keys. No transaction-level source is claimed.

[SQL management analysis](sql/management_review.sql) | [Python analysis](src/analyze.py) | [Dashboard generation](src/build_review.py) | [Numerical outputs](outputs/)

Run locally using Python 3.10+:

```bash
pip install -r requirements.txt
python src/analyze.py
python src/build_review.py
python -m unittest discover -s tests
```

The build checks unique store-quarter keys, completeness, financial reconciliation, dimension consistency and SQLite referential integrity. The separate analysis script reproduces the original peer-average scenario.

## What-if scenario and limitations

Across both years, the original synthetic baseline totals €20.56m revenue and €2.79m operating profit (13.58% operating margin). A peer-average benchmarking exercise suggests €775.9k in theoretical gross savings and a modeled 17.36% margin across two years. This is **not a forecast, implementation result or guaranteed saving**. Rent is often contractually fixed, payroll affects capacity and service, and waste accounting may overlap with other costs. Savings additivity, causal effects and implementation costs have not been independently established. The management dashboard deliberately presents baseline actuals within the synthetic scenario, not the hypothetical savings.

Data were generated for a fictional case study, then analyzed with AI-assisted Python and SQL. Validation and business interpretation require human review. The underlying data are quarterly aggregates; raw ETL and the original Power BI report are not included in this review draft.

## Status

Public portfolio release (V2). The static dashboard is included; the original Power BI report and raw transaction-level ETL are outside the scope of this release.
