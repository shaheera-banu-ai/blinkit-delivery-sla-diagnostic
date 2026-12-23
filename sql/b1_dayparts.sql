-- B1: Orders, late orders, and SLA compliance by day-part (Morning, Midday, Afternoon, Evening, Night)
SELECT
    CASE
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) BETWEEN 7 AND 10 THEN 'Morning (07-10)'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) BETWEEN 11 AND 14 THEN 'Midday (11-14)'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) BETWEEN 15 AND 18 THEN 'Afternoon (15-18)'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) BETWEEN 19 AND 21 THEN 'Evening (19-21)'
        ELSE 'Night (22-23)'
    END AS daypart,
    COUNT(*) AS orders,
    SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) AS late_orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance_pct
FROM orders_clean
WHERE status = 'delivered'
GROUP BY daypart
ORDER BY compliance_pct ASC;