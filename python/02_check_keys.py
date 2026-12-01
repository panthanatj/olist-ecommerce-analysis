import pandas as pd
from pathlib import Path

raw = Path("data/raw")
orders = pd.read_csv(raw / "olist_orders_dataset.csv")
customers = pd.read_csv(raw / "olist_customers_dataset.csv")
reviews = pd.read_csv(raw / "olist_order_reviews_dataset.csv")
items = pd.read_csv(raw / "olist_order_items_dataset.csv")
products = pd.read_csv(raw / "olist_products_dataset.csv")
sellers = pd.read_csv(raw / "olist_sellers_dataset.csv")
translation = pd.read_csv(raw / "product_category_name_translation.csv")

print("Repeated order_id in orders:", orders["order_id"].duplicated().sum())
print("Repeated customer_id in customers:", customers["customer_id"].duplicated().sum())
print("Repeated product_id in products:", products["product_id"].duplicated().sum())
print("Repeated seller_id in sellers:", sellers["seller_id"].duplicated().sum())
print("Repeated review_id in reviews:", reviews["review_id"].duplicated().sum())

print("Orders with more than one review:", (reviews["order_id"].value_counts() > 1).sum())
print("Orders with no review:", (~orders["order_id"].isin(reviews["order_id"])).sum())

delivered = pd.to_datetime(orders["order_delivered_customer_date"])
purchased = pd.to_datetime(orders["order_purchase_timestamp"])
print("Delivered before purchase:", (delivered < purchased).sum())
print("Status 'delivered' but no delivery date:",
      ((orders["order_status"] == "delivered") & delivered.isna()).sum())

print("Items with price <= 0:", (items["price"] <= 0).sum())
print("Items with freight < 0:", (items["freight_value"] < 0).sum())

missing_cats = set(products["product_category_name"].dropna()) - set(translation["product_category_name"])
print("Categories missing from translation table:", missing_cats)