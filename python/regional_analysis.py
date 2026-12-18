
import pandas as pd
from pathlib import Path

DATA_DIR = Path("dataset/cleaned")

orders = pd.read_csv(DATA_DIR / "orders.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")

# Convert date columns
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"], errors="coerce"
)

orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"], errors="coerce"
)

# Merge orders with customer locations
data = orders.merge(
    customers[["customer_id", "customer_state"]],
    on="customer_id",
    how="left"
)

# Calculate delivery days
data["delivery_days"] = (
    data["order_delivered_customer_date"]
    - data["order_purchase_timestamp"]
).dt.total_seconds() / 86400

# Regional analysis
regional = (
    data.groupby("customer_state")
    .agg(
        total_orders=("order_id", "nunique"),
        avg_delivery_days=("delivery_days", "mean"),
        delivered_orders=("delivery_days", "count")
    )
    .sort_values("total_orders", ascending=False)
)

print("\n========== TOP 10 STATES BY ORDERS ==========")
print(regional.head(10).round(2).to_string())

print("\n========== TOP 10 STATES BY DELIVERY TIME ==========")
print(
    regional.sort_values(
        "avg_delivery_days", ascending=False
    ).head(10).round(2).to_string()
)
