CREATE TABLE dim_store (
 store_id INTEGER PRIMARY KEY,
 city TEXT NOT NULL,
 area TEXT NOT NULL
);
CREATE TABLE dim_period (
 quarter TEXT PRIMARY KEY,
 year INTEGER NOT NULL
);
CREATE TABLE fact_store_quarter (
 store_id INTEGER NOT NULL REFERENCES dim_store(store_id),
 quarter TEXT NOT NULL REFERENCES dim_period(quarter),
 labor_hours REAL, average_rating REAL, review_count INTEGER,
 revenue REAL NOT NULL, cogs REAL NOT NULL, orders INTEGER,
 operating_expenses REAL NOT NULL, rent REAL, payroll REAL, waste REAL,
 gross_profit REAL NOT NULL, operating_profit REAL NOT NULL,
 PRIMARY KEY (store_id, quarter)
);
