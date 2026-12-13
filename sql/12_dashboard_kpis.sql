
-- E-Commerce Business KPI Dashboard

CREATE OR REPLACE VIEW dashboard_kpis AS

WITH sales_summary AS (
    SELECT
        COUNT(DISTINCT o.order_id) AS total_orders,

        COUNT(DISTINCT c.customer_unique_id) AS total_customers,

        COUNT(DISTINCT oi.product_id) AS unique_products,

        COUNT(DISTINCT oi.seller_id) AS active_sellers,

        ROUND(SUM(oi.price)::numeric, 2) AS total_revenue,

        ROUND(SUM(oi.freight_value)::numeric, 2) AS total_freight,

        ROUND(
            SUM(oi.price)::numeric /
            NULLIF(COUNT(DISTINCT o.order_id), 0),
            2
        ) AS average_order_value

    FROM orders o

    JOIN customers c
        ON o.customer_id = c.customer_id

    JOIN order_items oi
        ON o.order_id = oi.order_id

    WHERE o.order_status = 'delivered'
),

review_summary AS (
    SELECT
        ROUND(AVG(review_score::numeric), 2) AS average_review_score
    FROM reviews
    WHERE review_score BETWEEN 1 AND 5
)

SELECT
    s.total_orders,
    s.total_customers,
    s.unique_products,
    s.active_sellers,
    s.total_revenue,
    s.total_freight,
    s.average_order_value,
    r.average_review_score

FROM sales_summary s
CROSS JOIN review_summary r;


-- Display dashboard KPIs

SELECT *
FROM dashboard_kpis;
