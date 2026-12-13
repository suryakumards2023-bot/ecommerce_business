
-- E-Commerce Business Overview

-- 1. Total number of orders
SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM orders;


-- 2. Total number of customers
SELECT
    COUNT(DISTINCT customer_id) AS total_customers
FROM customers;


-- 3. Total product sales revenue
SELECT
    ROUND(SUM(price)::numeric, 2) AS total_sales_revenue
FROM order_items;


-- 4. Total freight revenue
SELECT
    ROUND(SUM(freight_value)::numeric, 2) AS total_freight
FROM order_items;


-- 5. Average order value (product sales)
SELECT
    ROUND(
        SUM(price)::numeric /
        NULLIF(COUNT(DISTINCT order_id), 0),
        2
    ) AS average_order_value
FROM order_items;


-- 6. Orders by status
SELECT
    order_status,
    COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;
