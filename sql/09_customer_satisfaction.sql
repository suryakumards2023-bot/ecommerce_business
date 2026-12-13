
-- Customer Review and Satisfaction Analysis

-- 1. Overall review statistics

SELECT
    COUNT(*) AS total_reviews,

    ROUND(AVG(review_score::numeric), 2) AS average_review_score,

    COUNT(*) FILTER (
        WHERE review_score = 5
    ) AS five_star_reviews,

    COUNT(*) FILTER (
        WHERE review_score = 1
    ) AS one_star_reviews

FROM reviews;


-- 2. Review distribution

SELECT
    review_score,

    COUNT(*) AS total_reviews,

    ROUND(
        COUNT(*) * 100.0 /
        NULLIF(SUM(COUNT(*)) OVER (), 0),
        2
    ) AS review_percentage

FROM reviews

WHERE review_score BETWEEN 1 AND 5

GROUP BY review_score

ORDER BY review_score DESC;


-- 3. Positive vs negative reviews

SELECT
    CASE
        WHEN review_score >= 4 THEN 'Positive'
        WHEN review_score = 3 THEN 'Neutral'
        ELSE 'Negative'
    END AS customer_feedback,

    COUNT(*) AS total_reviews

FROM reviews

WHERE review_score BETWEEN 1 AND 5

GROUP BY 1

ORDER BY total_reviews DESC;
