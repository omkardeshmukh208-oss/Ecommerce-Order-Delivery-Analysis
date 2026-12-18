
import pandas as pd
from pathlib import Path

DATA_DIR = Path("dataset")
OUTPUT_DIR = DATA_DIR / "cleaned"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load all datasets
files = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}

for name, filename in files.items():

    print(f"\nCleaning {filename}...")

    df = pd.read_csv(DATA_DIR / filename)

    # Remove exact duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    removed = before - len(df)

    # Convert date columns
    for col in df.columns:
        if "date" in col or "timestamp" in col:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    # Clean text columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Save cleaned dataset
    output_file = OUTPUT_DIR / f"{name}.csv"
    df.to_csv(output_file, index=False)

    print("Original records:", before)
    print("Duplicates removed:", removed)
    print("Final records:", len(df))
    print("Saved:", output_file)

print("\nAll datasets cleaned successfully!")
