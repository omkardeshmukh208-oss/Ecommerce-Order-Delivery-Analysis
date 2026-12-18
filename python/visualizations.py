
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

DATA_DIR = Path("dataset/cleaned")
IMAGE_DIR = Path("images")

IMAGE_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

# Load data
orders = pd.read_csv(DATA_DIR / "orders.csv")
items = pd.read_csv(DATA_DIR / "order_items.csv")
payments = pd.read_csv(DATA_DIR / "payments.csv")
reviews = pd.read_csv(DATA_DIR / "reviews.csv")
products = pd.read_csv(DATA_DIR / "products.csv")
customers = pd.read_csv(DATA_DIR / "customers.csv")

# Convert dates
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"]
)

orders["order_estimated_delivery_date"] = pd.to_datetime(
    orders["order_estimated_delivery_date"]
)

# 1. Monthly orders trend
monthly = (
    orders.groupby(
        orders["order_purchase_timestamp"].dt.to_period("M")
    )["order_id"].nunique()
)

plt.figure(figsize=(12, 6))
monthly.index = monthly.index.astype(str)
monthly.plot(marker="o")
plt.title("Monthly Order Trend")
plt.xlabel("Month")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(IMAGE_DIR / "monthly_orders.png")
plt.close()

# 2. Top 10 product categories
category_data = items.merge(products, on="product_id")

category_sales = (
    category_data.groupby("product_category_name")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(12, 6))
category_sales.sort_values().plot(kind="barh")
plt.title("Top 10 Product Categories by Sales")
plt.xlabel("Sales (R$)")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "top_categories.png")
plt.close()

# 3. Delivery status
delivered = orders[
    orders["order_delivered_customer_date"].notna()
].copy()

delivered["delivery_status"] = (
    delivered["order_delivered_customer_date"]
    <= delivered["order_estimated_delivery_date"]
).map({True: "On Time", False: "Delayed"})

plt.figure(figsize=(7, 5))
delivered["delivery_status"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.title("On-Time vs Delayed Deliveries")
plt.ylabel("")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "delivery_status.png")
plt.close()

# 4. Review score distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=reviews, x="review_score")
plt.title("Customer Review Score Distribution")
plt.xlabel("Review Score")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "review_scores.png")
plt.close()

# 5. Top 10 states by orders
regional = orders.merge(
    customers[["customer_id", "customer_state"]],
    on="customer_id"
)

top_states = regional["customer_state"].value_counts().head(10)

plt.figure(figsize=(10, 6))
top_states.sort_values().plot(kind="barh")
plt.title("Top 10 States by Order Volume")
plt.xlabel("Number of Orders")
plt.ylabel("State")
plt.tight_layout()
plt.savefig(IMAGE_DIR / "top_states.png")
plt.close()

print("All 5 visualizations created successfully!")
print("Check the images folder.")
