
-- Seller Performance Analysis

SELECT
    oi.seller_id,

    s.seller_city,
    s.seller_state,

    COUNT(DISTINCT oi.order_id) AS total_orders,

    COUNT(oi.order_item_id) AS total_items_sold,

    ROUND(SUM(oi.price)::numeric, 2) AS total_revenue,

    ROUND(AVG(oi.price)::numeric, 2) AS average_product_price

FROM order_items oi

JOIN sellers s
    ON oi.seller_id = s.seller_id

GROUP BY
    oi.seller_id,
    s.seller_city,
    s.seller_state

ORDER BY total_revenue DESC;
