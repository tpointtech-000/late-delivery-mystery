-- Late Delivery Mystery: analysis queries
-- Late = delivered more than 5 minutes after the promised time (late_flag = 1)

-- Query 1: How big is the problem?
SELECT COUNT(*)                         AS total_orders,
       SUM(late_flag)                   AS late_orders,
       ROUND(AVG(late_flag) * 100, 2)   AS late_pct
FROM orders_clean;

-- Query 2: Does the weather matter?
SELECT weather,
       COUNT(*)                       AS total_orders,
       SUM(late_flag)                 AS late_orders,
       ROUND(AVG(late_flag) * 100, 2) AS late_pct
FROM orders_clean
GROUP BY weather
ORDER BY late_pct DESC;

-- Query 3: Which areas are worst?
SELECT area,
       COUNT(*)                       AS total_orders,
       SUM(late_flag)                 AS late_orders,
       ROUND(AVG(late_flag) * 100, 2) AS late_pct
FROM orders_clean
GROUP BY area
ORDER BY late_pct DESC;

-- Query 4: Which hours are worst?
SELECT order_hour,
       COUNT(*)                       AS total_orders,
       SUM(late_flag)                 AS late_orders,
       ROUND(AVG(late_flag) * 100, 2) AS late_pct
FROM orders_clean
GROUP BY order_hour
ORDER BY order_hour;

-- Query 5: Rush hours vs normal hours
SELECT CASE WHEN order_hour IN (13, 14, 20, 21, 22)
            THEN 'Rush' ELSE 'Normal' END   AS time_type,
       COUNT(*)                             AS total_orders,
       SUM(late_flag)                       AS late_orders,
       ROUND(AVG(late_flag) * 100, 2)       AS late_pct
FROM orders_clean
GROUP BY time_type
ORDER BY late_pct DESC;

-- Query 6: Does distance matter?
SELECT CASE WHEN distance_km <= 3 THEN 'Up to 3 km'
            WHEN distance_km <= 5 THEN '3-5 km'
            WHEN distance_km <= 8 THEN '5-8 km'
            ELSE '8+ km' END               AS distance_band,
       COUNT(*)                            AS total_orders,
       SUM(late_flag)                      AS late_orders,
       ROUND(AVG(late_flag) * 100, 2)      AS late_pct
FROM orders_clean
WHERE distance_km IS NOT NULL
GROUP BY distance_band
ORDER BY MIN(distance_km);
