-- Independent denominator check on eligible lines. Count dates, not invoices.
WITH activity AS (
 SELECT buyer, COUNT(DISTINCT CASE WHEN mon<=3 THEN DateKey END) AS active_days,
 MAX(CASE WHEN mon BETWEEN 4 AND 6 THEN 1 ELSE 0 END) AS returned
 FROM purchases WHERE yr=2011 AND buyer IS NOT NULL AND qty>0 GROUP BY buyer
)
SELECT MIN(active_days,3) AS depth, COUNT(*) AS buyers, SUM(returned) AS events
 FROM activity WHERE active_days>0 GROUP BY MIN(active_days,3) ORDER BY depth
