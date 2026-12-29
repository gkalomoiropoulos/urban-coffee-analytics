-- SQLite. Import data/store_quarter_financials.csv as store_quarter_financials.
-- Cast numeric values if imported as text.
SELECT quarter, SUM(revenue) AS revenue, SUM(operating_profit) AS operating_profit,
       ROUND(100.0*SUM(operating_profit)/NULLIF(SUM(revenue),0),2) AS margin_pct
FROM store_quarter_financials GROUP BY quarter ORDER BY quarter;

SELECT store_id, city, area, SUM(revenue) AS revenue, SUM(operating_profit) AS operating_profit,
       SUM(CASE WHEN CAST(operating_profit AS REAL)<0 THEN 1 ELSE 0 END) AS loss_quarters
FROM store_quarter_financials GROUP BY store_id, city, area ORDER BY operating_profit;

SELECT store_id, quarter, COUNT(*) AS duplicates
FROM store_quarter_financials GROUP BY store_id,quarter HAVING COUNT(*)>1;
