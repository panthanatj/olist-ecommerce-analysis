CREATE VIEW IF NOT EXISTS order_freight_reviews AS
SELECT
    o.order_id,
    o.order_delivered_customer_date > o.order_estimated_delivery_date AS is_late,
    f.items_price,
    f.freight,
    100.0 * f.freight / f.items_price AS freight_pct,
    r.review_score
FROM orders o
JOIN (
    SELECT order_id,
           SUM(price) AS items_price,
           SUM(freight_value) AS freight
    FROM order_items
    GROUP BY order_id
) f ON o.order_id = f.order_id
JOIN order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL;

  -- Query 1: Review score by freight as a share of item price
SELECT
    CASE
        WHEN freight_pct < 10 THEN '1. under 10%'
        WHEN freight_pct < 20 THEN '2. 10-20%'
        WHEN freight_pct < 30 THEN '3. 20-30%'
        WHEN freight_pct < 50 THEN '4. 30-50%'
        ELSE '5. 50% or more'
    END AS freight_share_of_price,
    COUNT(*) AS orders,
    ROUND(AVG(review_score), 2) AS avg_review_score
FROM order_freight_reviews
GROUP BY freight_share_of_price
ORDER BY freight_share_of_price;

-- Query 2: Review score by absolute freight cost (BRL)
SELECT
    CASE
        WHEN freight < 10 THEN '1. under 10'
        WHEN freight < 20 THEN '2. 10-20'
        WHEN freight < 30 THEN '3. 20-30'
        ELSE '4. 30 or more'
    END AS freight_cost,
    COUNT(*) AS orders,
    ROUND(AVG(review_score), 2) AS avg_review_score
FROM order_freight_reviews
GROUP BY freight_cost
ORDER BY freight_cost;

-- Query 3: Does the pattern hold after separating late and on-time orders?
SELECT
    CASE WHEN freight_pct < 20 THEN 'low freight (under 20%)'
         ELSE 'high freight (20% or more)' END AS freight_level,
    CASE WHEN is_late = 1 THEN 'late' ELSE 'on time' END AS delivery,
    COUNT(*) AS orders,
    ROUND(AVG(review_score), 2) AS avg_review_score
FROM order_freight_reviews
GROUP BY freight_level, delivery
ORDER BY freight_level, delivery;