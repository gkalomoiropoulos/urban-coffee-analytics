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

Financial columns use euros; labor hours use hours. The operating margin is the weighted total profit divided by total revenue. Waste classification relative to COGS/OPEX is not independently established; do not assume an additive saving without accounting review. Source: existing synthetic quarterly financials (2024–2025). No personally identifiable records are included. No raw-data cleaning issues were artificially inserted into these already aggregated outputs.
