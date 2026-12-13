
-- Customer Retention Analysis
-- Use customer_unique_id to identify actual repeat customers.

WITH customer_orders AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS total_orders
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
),

customer_segments AS (
    SELECT
        CASE
            WHEN total_orders = 1 THEN 'One-time Customer'
            ELSE 'Repeat Customer'
        END AS customer_type,
        COUNT(*) AS total_customers
    FROM customer_orders
    GROUP BY
        CASE
            WHEN total_orders = 1 THEN 'One-time Customer'
            ELSE 'Repeat Customer'
        END
)

SELECT
    customer_type,
    total_customers,
    ROUND(
        total_customers * 100.0 /
        SUM(total_customers) OVER (),
        2
    ) AS customer_percentage
FROM customer_segments
ORDER BY total_customers DESC;
