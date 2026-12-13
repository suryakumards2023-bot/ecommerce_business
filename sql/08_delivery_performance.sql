
-- Delivery Performance Analysis

SELECT
    COUNT(*) AS total_delivered_orders,

    COUNT(*) FILTER (
        WHERE delivery_status = 'on_time'
    ) AS on_time_deliveries,

    COUNT(*) FILTER (
        WHERE delivery_status = 'late'
    ) AS late_deliveries,

    COUNT(*) FILTER (
        WHERE delivery_status = 'not_delivered'
    ) AS unknown_delivery_status,

    ROUND(
        COUNT(*) FILTER (
            WHERE delivery_status = 'on_time'
        ) * 100.0 /
        NULLIF(
            COUNT(*) FILTER (
                WHERE delivery_status IN ('on_time', 'late')
            ),
            0
        ),
        2
    ) AS on_time_delivery_percentage,

    ROUND(
        AVG(delivery_delay_days::numeric) FILTER (
            WHERE delivery_status = 'late'
        ),
        2
    ) AS average_late_delay_days

FROM orders
WHERE order_status = 'delivered';
