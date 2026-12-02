import sqlite3
import pandas as pd
from pathlib import Path

out = Path("excel")
out.mkdir(exist_ok=True)
conn = sqlite3.connect("data/olist_clean.db")

queries = {
    "monthly_revenue": """
        SELECT strftime('%Y-%m', o.order_purchase_timestamp) AS month,
               COUNT(DISTINCT o.order_id) AS orders,
               ROUND(SUM(oi.price), 2) AS revenue
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        WHERE o.order_status = 'delivered'
        GROUP BY month
        ORDER BY month""",

    "category_revenue": """
        SELECT t.product_category_name_english AS category,
               COUNT(DISTINCT o.order_id) AS orders,
               ROUND(SUM(oi.price), 2) AS revenue
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        JOIN products p ON oi.product_id = p.product_id
        JOIN product_category_name_translation t
            ON p.product_category_name = t.product_category_name
        WHERE o.order_status = 'delivered'
        GROUP BY category
        ORDER BY revenue DESC""",

    "state_summary": """
        WITH rev AS (
            SELECT c.customer_state AS state,
                   COUNT(DISTINCT o.order_id) AS orders,
                   ROUND(SUM(oi.price), 2) AS revenue
            FROM orders o
            JOIN customers c ON o.customer_id = c.customer_id
            JOIN order_items oi ON o.order_id = oi.order_id
            WHERE o.order_status = 'delivered'
            GROUP BY c.customer_state
        ),
        deliv AS (
            SELECT c.customer_state AS state,
                   ROUND(AVG(julianday(o.order_delivered_customer_date)
                             - julianday(o.order_purchase_timestamp)), 1) AS avg_delivery_days,
                   ROUND(100.0 * SUM(CASE WHEN o.order_delivered_customer_date
                                               > o.order_estimated_delivery_date
                                          THEN 1 ELSE 0 END) / COUNT(*), 1) AS late_pct
            FROM orders o
            JOIN customers c ON o.customer_id = c.customer_id
            WHERE o.order_status = 'delivered'
              AND o.order_delivered_customer_date IS NOT NULL
            GROUP BY c.customer_state
        )
        SELECT rev.state, rev.orders, rev.revenue,
               deliv.avg_delivery_days, deliv.late_pct
        FROM rev JOIN deliv ON rev.state = deliv.state
        ORDER BY rev.revenue DESC""",

    "freight_vs_reviews": """
        SELECT CASE
                   WHEN freight_pct < 10 THEN '1. under 10%'
                   WHEN freight_pct < 20 THEN '2. 10-20%'
                   WHEN freight_pct < 30 THEN '3. 20-30%'
                   WHEN freight_pct < 50 THEN '4. 30-50%'
                   ELSE '5. 50% or more'
               END AS freight_share_of_price,
               CASE WHEN is_late = 1 THEN 'late' ELSE 'on time' END AS delivery,
               COUNT(*) AS orders,
               ROUND(AVG(review_score), 2) AS avg_review_score
        FROM order_freight_reviews
        GROUP BY freight_share_of_price, delivery
        ORDER BY freight_share_of_price, delivery""",
}

for name, sql in queries.items():
    df = pd.read_sql(sql, conn)
    df.to_csv(out / f"{name}.csv", index=False)
    print(f"Saved excel/{name}.csv ({len(df)} rows)")

conn.close()