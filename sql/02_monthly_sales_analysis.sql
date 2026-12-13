
-- Monthly Sales Trend Analysis

SELECT
    DATE_TRUNC(
        'month',
        CAST(o.order_purchase_timestamp AS TIMESTAMP)
    ) AS sales_month,

    COUNT(DISTINCT o.order_id) AS total_orders,

    COUNT(DISTINCT o.customer_id) AS total_customers,

    ROUND(SUM(oi.price)::numeric, 2) AS total_revenue,

    ROUND(SUM(oi.freight_value)::numeric, 2) AS total_freight,

    ROUND(AVG(oi.price)::numeric, 2) AS average_product_price

FROM orders o

JOIN order_items oi
    ON o.order_id = oi.order_id

WHERE o.order_status = 'delivered'
  AND NULLIF(o.order_purchase_timestamp, '') IS NOT NULL

GROUP BY 1

ORDER BY sales_month;
