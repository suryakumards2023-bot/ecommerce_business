# 1. Monthly sales trend

CREATE OR REPLACE VIEW powerbi_monthly_sales AS

SELECT
    DATE_TRUNC(
        'month',
        NULLIF(TRIM(o.order_purchase_timestamp), '')::timestamp
    ) AS sales_month,

    COUNT(DISTINCT o.order_id) AS total_orders,

    ROUND(SUM(oi.price)::numeric, 2) AS total_revenue,

    ROUND(SUM(oi.freight_value)::numeric, 2) AS total_freight

FROM orders o

JOIN order_items oi
    ON o.order_id = oi.order_id

WHERE o.order_status = 'delivered'
  AND NULLIF(TRIM(o.order_purchase_timestamp), '') IS NOT NULL

GROUP BY 1;

# 2. Category performance

CREATE OR REPLACE VIEW powerbi_category_sales AS

SELECT
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name,
        'unknown'
    ) AS category_name,

    COUNT(oi.order_item_id) AS items_sold,

    COUNT(DISTINCT oi.order_id) AS total_orders,

    ROUND(SUM(oi.price)::numeric, 2) AS total_revenue

FROM order_items oi

JOIN products p
    ON oi.product_id = p.product_id

LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name

GROUP BY 1;

# 3. Customer retention

CREATE OR REPLACE VIEW powerbi_customer_retention AS

WITH customer_orders AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS total_orders

    FROM orders o

    JOIN customers c
        ON o.customer_id = c.customer_id

    WHERE o.order_status = 'delivered'

    GROUP BY c.customer_unique_id
)

SELECT
    CASE
        WHEN total_orders = 1 THEN 'One-time Customer'
        ELSE 'Repeat Customer'
    END AS customer_type,

    COUNT(*) AS total_customers

FROM customer_orders

GROUP BY 1;

# 4. Delivery performance

CREATE OR REPLACE VIEW powerbi_delivery_performance AS

SELECT
    delivery_status,

    COUNT(*) AS total_orders,

    ROUND(
        AVG(delivery_delay_days::numeric),
        2
    ) AS average_delay_days

FROM orders

WHERE order_status = 'delivered'

GROUP BY delivery_status;

# After executing the SQL, run:
SELECT * FROM powerbi_monthly_sales;

SELECT * FROM powerbi_category_sales
ORDER BY total_revenue DESC;

SELECT * FROM powerbi_customer_retention;

SELECT * FROM powerbi_delivery_performance;
