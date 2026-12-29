# Urban Coffee | Store Profitability & Cost Control

A financial analysis of a coffee chain with 30 stores. The project uses synthetic data for 2024 and 2025.

## Business question

Sales grew in 2025, but profit fell. What caused the decline, which stores need attention, and where could the business reduce costs?

## Key findings

Revenue increased by **1.38%** to €10.35 million in 2025, while operating profit fell by **4.35%** to €1.37 million. Operating costs increased by €164,529. Staff costs also increased by €130,904. Seven stores made a loss in at least one quarter during the two-year period.

## Power BI report

[Download the original Power BI report (.pbix)](powerbi/Urban_Coffee.pbix) and open it in Power BI Desktop to explore the results.

| Report page | What you can explore |
|---|---|
| Executive Dashboard | Select a store and year to see revenue, profit and margins. |
| KPI Benchmarking | Compare store costs and performance by year and quarter. |
| Store Diagnostics | Select a store and KPI and compare its results with the chain average. |
| Performance Gaps | Select a store and KPI to see the gap from the chain average over time. |

### Executive Dashboard

Revenue, profit and operating margin for the Kypseli store in 2025.

![Executive Dashboard with Kypseli and 2025 selected](assets/screenshots/executive-dashboard-kypseli.webp)

### KPI Benchmarking

Store-level costs, margins and customer ratings for the fourth quarter of 2025.

![KPI Benchmarking for Q4 2025](assets/screenshots/kpi-benchmarking.webp)

### Store Diagnostics

Compare a selected store and KPI with the chain average. This example shows how other expenses at the Kolonaki store changed from 2024 to 2025.

![Store Diagnostics with Kolonaki and Other Expenses selected](assets/screenshots/store-diagnostics.webp)

### Performance Gaps

The difference between payroll costs as a share of revenue at the Katerini store and the chain average from 2024 to 2025.

![Performance Gaps with Katerini and Payroll selected](assets/screenshots/performance-gaps.webp)

A [separate Python summary chart](assets/management_dashboard.png) is also available. It is not a screenshot of the Power BI report.

## Financial performance

| Metric | 2024 | 2025 | Change |
|---|---:|---:|---:|
| Revenue | €10,211,322 | €10,352,324 | +1.38% |
| Operating profit | €1,427,525 | €1,365,420 | −4.35% |
| Operating profit margin | 13.98% | 13.19% | −0.79 percentage points |
| Staff costs | €3,822,598 | €3,953,502 | +€130,904 |

The business earned €141,002 in additional revenue. However, the cost of goods sold (COGS) increased by €38,577 and operating costs rose by €164,529. As a result, operating profit fell by €62,105.

If staff costs are included in the operating costs column, they account for about 80% of the increase. This makes staffing an important area to review.

## Store performance

Veria Center had the lowest operating profit margin (1.36%) over the two years and made a loss in four quarters. Thessaloniki Aristotelous had the second-lowest margin (2.64%) and made a loss in three quarters.

The quarterly results suggest possible seasonal patterns. However, two years of data are not enough to build a reliable long-term seasonal forecast.

## Recommendations

| Action | How to measure progress |
|---|---|
| Review staffing levels during busy and quiet periods. | Staff cost per order, gross profit per hour worked, customer satisfaction |
| Review the seven stores that made a quarterly loss, starting with Veria Center and Thessaloniki Aristotelous. | Quarterly profit margin, number of quarters with a loss |
| Look for ways to reduce waste and review rental costs. | Waste costs, rent as a share of revenue, actual savings |
| Monitor results after making changes. | Overall operating profit margin and service quality |

## Cost reduction scenario

Total revenue for both years was €20.56 million, with an operating profit of €2.79 million and a margin of 13.58%.

Comparing stores with the average performance of similar stores suggests possible gross savings of €775,900. Under this scenario, the operating profit margin would increase to 17.36%.

These figures are theoretical, not a forecast or actual savings. Rent may be fixed by contract, changes to staffing may affect service quality, and some waste costs may overlap with other expenses. The analysis does not prove that all savings can be achieved together or account for the full cost of making these changes.

## Dataset and tools

The dataset contains 240 records covering 30 stores and 8 quarters. The SQL data model has two dimension tables and one fact table.

- [Dataset (CSV)](data/store_quarter_financials.csv)
- [Data model](docs/data_model.md)
- [SQL queries](sql/management_review.sql)
- [Python analysis](src/analyze.py)
- [Dashboard generation](src/build_review.py)
- [Analysis results](outputs/)

The dataset is synthetic and does not contain real company records or individual sales transactions. The original interactive Power BI report is included in the repository.

## Run the analysis

Requires Python 3.10 or later.

```bash
pip install -r requirements.txt
python src/analyze.py
python src/build_review.py
python -m unittest discover -s tests
```

The checks cover missing values, duplicate store and quarter records, financial calculations and SQL table relationships.
