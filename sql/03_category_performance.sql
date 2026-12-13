
-- Product Category Performance Analysis

SELECT
    COALESCE(
        ct.product_category_name_english,
        p.product_category_name,
        'unknown'
    ) AS category_name,

    COUNT(oi.order_item_id) AS total_items_sold,

    COUNT(DISTINCT oi.order_id) AS total_orders,

    ROUND(SUM(oi.price)::numeric, 2) AS total_revenue,

    ROUND(AVG(oi.price)::numeric, 2) AS average_product_price

FROM order_items oi

JOIN products p
    ON oi.product_id = p.product_id

LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name

GROUP BY 1

ORDER BY total_revenue DESC;
