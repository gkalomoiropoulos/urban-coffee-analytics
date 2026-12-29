-- Yearly performance and YoY change.
WITH totals AS (
 SELECT p.year, SUM(f.revenue) AS revenue, SUM(f.operating_profit) AS profit,
  100.0*SUM(f.operating_profit)/NULLIF(SUM(f.revenue),0) AS margin_pct
 FROM fact_store_quarter f JOIN dim_period p ON f.quarter=p.quarter
 GROUP BY p.year
)
SELECT *, ROUND(100.0*(revenue-LAG(revenue) OVER(ORDER BY year))/NULLIF(LAG(revenue) OVER(ORDER BY year),0),2) AS revenue_yoy_pct,
 ROUND(100.0*(profit-LAG(profit) OVER(ORDER BY year))/NULLIF(LAG(profit) OVER(ORDER BY year),0),2) AS profit_yoy_pct
FROM totals ORDER BY year;
-- Store profitability and operational exception count.
SELECT s.store_id,s.city,s.area,SUM(f.revenue) AS revenue,SUM(f.operating_profit) AS profit,
 ROUND(100.0*SUM(f.operating_profit)/NULLIF(SUM(f.revenue),0),2) AS margin_pct,
 SUM(CASE WHEN f.operating_profit<0 THEN 1 ELSE 0 END) AS loss_quarters
FROM fact_store_quarter f JOIN dim_store s ON f.store_id=s.store_id
GROUP BY s.store_id,s.city,s.area ORDER BY margin_pct;
