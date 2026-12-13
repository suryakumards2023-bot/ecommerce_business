
-- Payment Method Analysis

-- 1. Payment method performance

SELECT
    payment_type,

    COUNT(*) AS total_transactions,

    COUNT(DISTINCT order_id) AS total_orders,

    ROUND(SUM(payment_value)::numeric, 2) AS total_payment_value,

    ROUND(AVG(payment_value)::numeric, 2) AS average_payment_value

FROM payments

GROUP BY payment_type

ORDER BY total_payment_value DESC;


-- 2. Installment analysis

SELECT
    payment_installments,

    COUNT(*) AS total_transactions,

    ROUND(SUM(payment_value)::numeric, 2) AS total_payment_value,

    ROUND(AVG(payment_value)::numeric, 2) AS average_payment_value

FROM payments

GROUP BY payment_installments

ORDER BY payment_installments;


-- 3. Overall payment summary

SELECT
    COUNT(*) AS total_transactions,

    COUNT(DISTINCT order_id) AS total_orders,

    ROUND(SUM(payment_value)::numeric, 2) AS total_payment_value,

    ROUND(AVG(payment_value)::numeric, 2) AS average_transaction_value,

    ROUND(MAX(payment_value)::numeric, 2) AS highest_transaction_value

FROM payments;
