
import pandas as pd
from pathlib import Path

DATA_DIR = Path("dataset/cleaned")

items = pd.read_csv(DATA_DIR / "order_items.csv")
products = pd.read_csv(DATA_DIR / "products.csv")
sellers = pd.read_csv(DATA_DIR / "sellers.csv")
translation = pd.read_csv(DATA_DIR / "category_translation.csv")

# Merge product information
data = items.merge(products, on="product_id", how="left")

# Translate Portuguese category names into English
data = data.merge(
    translation,
    on="product_category_name",
    how="left"
)

data["category"] = data["product_category_name_english"].fillna(
    "Unknown"
)

# Category analysis
category_sales = (
    data.groupby("category")
    .agg(
        total_sales=("price", "sum"),
        total_items=("order_item_id", "count"),
        average_price=("price", "mean")
    )
    .sort_values("total_sales", ascending=False)
)

# Seller analysis
seller_sales = (
    items.groupby("seller_id")
    .agg(
        total_sales=("price", "sum"),
        total_orders=("order_id", "nunique"),
        total_items=("order_item_id", "count")
    )
    .sort_values("total_sales", ascending=False)
    .head(10)
    .reset_index()
)

seller_sales = seller_sales.merge(
    sellers,
    on="seller_id",
    how="left"
)

# Freight analysis
total_freight = items["freight_value"].sum()
average_freight = items["freight_value"].mean()

# Display results
print("\n========== TOP 10 PRODUCT CATEGORIES ==========")
print(category_sales.head(10).round(2).to_string())

print("\n========== TOP 10 SELLERS ==========")
print(seller_sales.round(2).to_string(index=False))

print("\n========== FREIGHT ANALYSIS ==========")
print(f"Total Freight Charges: R$ {total_freight:,.2f}")
print(f"Average Freight per Item: R$ {average_freight:,.2f}")
