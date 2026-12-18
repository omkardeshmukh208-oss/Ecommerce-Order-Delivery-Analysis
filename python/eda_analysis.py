
import pandas as pd
from pathlib import Path

DATA_DIR = Path("dataset/cleaned")

orders = pd.read_csv(DATA_DIR / "orders.csv")
items = pd.read_csv(DATA_DIR / "order_items.csv")
payments = pd.read_csv(DATA_DIR / "payments.csv")
reviews = pd.read_csv(DATA_DIR / "reviews.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")

# Convert dates
date_columns = [
    "order_purchase_timestamp",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Business metrics
total_orders = orders["order_id"].nunique()
total_revenue = payments["payment_value"].sum()
total_items = len(items)
total_customers = customers["customer_unique_id"].nunique()
average_order_value = total_revenue / total_orders

# Order status
order_status = orders["order_status"].value_counts()

# Delivery analysis
delivered = orders[
    orders["order_delivered_customer_date"].notna()
].copy()

delivered["delivery_days"] = (
    delivered["order_delivered_customer_date"]
    - delivered["order_purchase_timestamp"]
).dt.total_seconds() / 86400

delivered["delivery_status"] = (
    delivered["order_delivered_customer_date"]
    <= delivered["order_estimated_delivery_date"]
).map({True: "On Time", False: "Delayed"})

delivery_counts = delivered["delivery_status"].value_counts()

on_time_percentage = (
    (delivery_counts.get("On Time", 0) / len(delivered)) * 100
)

delayed_percentage = (
    (delivery_counts.get("Delayed", 0) / len(delivered)) * 100
)

# Reviews
average_review_score = reviews["review_score"].mean()

# Monthly trends
orders["order_month"] = (
    orders["order_purchase_timestamp"].dt.to_period("M")
)

monthly_orders = orders.groupby("order_month")["order_id"].nunique()

# Display
print("\n========== BUSINESS OVERVIEW ==========")
print(f"Total Orders: {total_orders:,}")
print(f"Total Payment Value: R$ {total_revenue:,.2f}")
print(f"Total Items Purchased: {total_items:,}")
print(f"Unique Customers: {total_customers:,}")
print(f"Average Order Value: R$ {average_order_value:,.2f}")

print("\n========== ORDER STATUS ==========")
print(order_status.to_string())

print("\n========== DELIVERY PERFORMANCE ==========")
print(f"Delivered Orders: {len(delivered):,}")
print(f"Average Delivery Time: {delivered['delivery_days'].mean():.2f} days")
print(f"On-Time Delivery: {on_time_percentage:.2f}%")
print(f"Delayed Delivery: {delayed_percentage:.2f}%")

print("\n========== CUSTOMER REVIEWS ==========")
print(f"Average Review Score: {average_review_score:.2f} / 5")

print("\n========== MONTHLY ORDERS ==========")
print(monthly_orders.to_string())
