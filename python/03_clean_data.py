import pandas as pd
from pathlib import Path

raw = Path("data/raw")
clean = Path("data/clean")
clean.mkdir(exist_ok=True)
log = []

def note(text):
    print(text)
    log.append(text)

# 1. orders: convert text to real dates
orders = pd.read_csv(raw / "olist_orders_dataset.csv")
for col in ["order_purchase_timestamp", "order_approved_at",
            "order_delivered_carrier_date", "order_delivered_customer_date",
            "order_estimated_delivery_date"]:
    orders[col] = pd.to_datetime(orders[col])
note("orders: converted 5 date columns to datetime")
no_date = ((orders["order_status"] == "delivered")
           & orders["order_delivered_customer_date"].isna()).sum()
note(f"orders: {no_date} delivered orders have no delivery date (kept, exclude from delivery analysis)")
orders.to_csv(clean / "orders.csv", index=False)

# 2. order_items: convert date
items = pd.read_csv(raw / "olist_order_items_dataset.csv")
items["shipping_limit_date"] = pd.to_datetime(items["shipping_limit_date"])
note("order_items: converted shipping_limit_date to datetime")
items.to_csv(clean / "order_items.csv", index=False)

# 3. order_reviews: convert dates, keep the latest review per order
reviews = pd.read_csv(raw / "olist_order_reviews_dataset.csv")
reviews["review_creation_date"] = pd.to_datetime(reviews["review_creation_date"])
reviews["review_answer_timestamp"] = pd.to_datetime(reviews["review_answer_timestamp"])
before = len(reviews)
reviews = (reviews.sort_values("review_answer_timestamp")
                  .drop_duplicates(subset="order_id", keep="last"))
note(f"order_reviews: {before} -> {len(reviews)} rows (kept latest review per order)")
reviews.to_csv(clean / "order_reviews.csv", index=False)

# 4. products: fix column names, label missing categories
products = pd.read_csv(raw / "olist_products_dataset.csv")
products = products.rename(columns={
    "product_name_lenght": "product_name_length",
    "product_description_lenght": "product_description_length"})
n_missing = products["product_category_name"].isna().sum()
products["product_category_name"] = products["product_category_name"].fillna("unknown")
note(f"products: renamed 2 misspelled columns; labeled {n_missing} missing categories as 'unknown'")
products.to_csv(clean / "products.csv", index=False)

# 5. translation table: add missing translations
translation = pd.read_csv(raw / "product_category_name_translation.csv")
extra = pd.DataFrame({
    "product_category_name": ["pc_gamer",
                              "portateis_cozinha_e_preparadores_de_alimentos",
                              "unknown"],
    "product_category_name_english": ["pc_gamer",
                                      "portable_kitchen_food_preparers",
                                      "unknown"]})
translation = pd.concat([translation, extra], ignore_index=True)
note("translation: added 3 rows (2 missing categories + 'unknown')")
translation.to_csv(clean / "product_category_name_translation.csv", index=False)

# 6. geolocation: remove exact duplicates
geo = pd.read_csv(raw / "olist_geolocation_dataset.csv")
before = len(geo)
geo = geo.drop_duplicates()
note(f"geolocation: {before} -> {len(geo)} rows (removed exact duplicates)")
geo.to_csv(clean / "geolocation.csv", index=False)

# 7. tables with no changes needed
pd.read_csv(raw / "olist_customers_dataset.csv").to_csv(clean / "customers.csv", index=False)
pd.read_csv(raw / "olist_sellers_dataset.csv").to_csv(clean / "sellers.csv", index=False)
pd.read_csv(raw / "olist_order_payments_dataset.csv").to_csv(clean / "order_payments.csv", index=False)
note("customers, sellers, order_payments: no changes needed")

Path("docs/cleaning_log.txt").write_text("\n".join(log))
print("\nDone. Clean files are in data/clean, log saved to docs/cleaning_log.txt")