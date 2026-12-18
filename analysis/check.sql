-- Integer pence. This runs on the eligible lines before any aggregation.
SELECT yr, market, mon, segment,
 SUM(CASE WHEN pennies>0 THEN pennies ELSE 0 END) gross,
 SUM(CASE WHEN pennies<0 THEN -pennies ELSE 0 END) credits,
 SUM(pennies) net,
 COUNT(DISTINCT CASE WHEN pennies>0 THEN invoice END) orders
 FROM ledger GROUP BY yr,market,mon,segment
