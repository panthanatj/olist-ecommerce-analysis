import sqlite3
import pandas as pd
from pathlib import Path

clean = Path("data/clean")
conn = sqlite3.connect("data/olist_clean.db")

# Load every clean CSV as a table
for file in sorted(clean.glob("*.csv")):
    df = pd.read_csv(file)
    df.to_sql(file.stem, conn, if_exists="replace", index=False)
    print(f"Loaded {file.stem}: {len(df)} rows")

# Verify the cleaning worked
checks = [
    ("orders rows", "SELECT COUNT(*) FROM orders", 99441),
    ("order_reviews rows", "SELECT COUNT(*) FROM order_reviews", 98673),
    ("orders with more than one review",
     "SELECT COUNT(*) FROM (SELECT order_id FROM order_reviews GROUP BY order_id HAVING COUNT(*) > 1)", 0),
    ("orders with no review",
     "SELECT COUNT(*) FROM orders o LEFT JOIN order_reviews r ON o.order_id = r.order_id WHERE r.order_id IS NULL", 768),
    ("products labeled unknown",
     "SELECT COUNT(*) FROM products WHERE product_category_name = 'unknown'", 610),
    ("order items with no category translation",
     """SELECT COUNT(*) FROM order_items oi
        JOIN products p ON oi.product_id = p.product_id
        LEFT JOIN product_category_name_translation t
            ON p.product_category_name = t.product_category_name
        WHERE t.product_category_name IS NULL""", 0),
]

print("\nChecks:")
for name, query, expected in checks:
    result = conn.execute(query).fetchone()[0]
    status = "PASS" if result == expected else "FAIL"
    print(f"{status} | {name}: {result} (expected {expected})")

conn.close()