# Data model

The original synthetic Urban Coffee V3 quarterly financials table contains one observation per store and quarter. The normalized model is derived from these same observations, not invented transaction data.

```mermaid
erDiagram
  DIM_STORE ||--o{ FACT_STORE_QUARTER : identifies
  DIM_PERIOD ||--o{ FACT_STORE_QUARTER : dates
  DIM_STORE {
    int store_id PK
    string city
    string area
  }
  DIM_PERIOD {
    string quarter PK
    int year
  }
  FACT_STORE_QUARTER {
    int store_id PK, FK
    string quarter PK, FK
    float revenue
    float cogs
    float operating_expenses
    float operating_profit
    float rent
    float payroll
    float waste
    int orders
    float labor_hours
    float average_rating
    int review_count
  }
```

All financial amounts are in euros (€). Working time is measured in hours. The operating profit margin is total operating profit divided by total revenue.

It is not clear whether waste costs are already included in the cost of goods sold (COGS) or operating costs. Check the accounting records before adding savings from different cost categories together.

The dataset contains synthetic quarterly financial results for 2024 and 2025. It does not contain personal information or individual sales records. The data was already summarized by store and quarter, so no artificial data errors were added.
