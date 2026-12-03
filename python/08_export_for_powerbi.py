import sqlite3
import pandas as pd
from pathlib import Path

out = Path("data/dashboard")
out.mkdir(parents=True, exist_ok=True)
conn = sqlite3.connect("data/olist_clean.db")

orders_sql = """
SELECT o.order_id,
       c.customer_unique_id,
       c.customer_state,
       date(o.order_purchase_timestamp) AS purchase_date,
       strftime('%Y-%m-01', o.order_purchase_timestamp) AS purchase_month,
       date(o.order_delivered_customer_date) AS delivered_date,
       date(o.order_estimated_delivery_date) AS estimated_date,
       ROUND(julianday(o.order_delivered_customer_date)
             - julianday(o.order_purchase_timestamp), 1) AS delivery_days,
       CASE WHEN o.order_delivered_customer_date IS NULL THEN NULL
            WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date THEN 1
            ELSE 0 END AS is_late,
       f.items_price,
       f.freight_value,
       r.review_score
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN (SELECT order_id,
             SUM(price) AS items_price,
             SUM(freight_value) AS freight_value
      FROM order_items
      GROUP BY order_id) f ON o.order_id = f.order_id
LEFT JOIN order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
"""

category_sql = """
SELECT oi.order_id,
       t.product_category_name_english AS category,
       ROUND(SUM(oi.price), 2) AS revenue
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id
JOIN products p ON oi.product_id = p.product_id
JOIN product_category_name_translation t
    ON p.product_category_name = t.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY oi.order_id, category
"""

orders = pd.read_sql(orders_sql, conn)
categories = pd.read_sql(category_sql, conn)
orders.to_csv(out / "fact_orders.csv", index=False)
categories.to_csv(out / "fact_categories.csv", index=False)

print("fact_orders rows:", len(orders))
print("fact_orders revenue:", round(orders["items_price"].sum(), 2))
print("late %:", round(100 * orders["is_late"].mean(), 1))
print("fact_categories rows:", len(categories))
print("fact_categories revenue:", round(categories["revenue"].sum(), 2))
conn.close()