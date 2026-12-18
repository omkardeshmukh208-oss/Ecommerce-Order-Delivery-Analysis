
import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Load database credentials
load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")
DB_PORT = os.getenv("DB_PORT", "3306")

# Create MySQL connection
connection_string = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(connection_string)

# Dataset folder
DATA_FOLDER = "dataset/cleaned"

# CSV files and MySQL table names
datasets = {
    "customers": "customers",
    "orders": "orders",
    "order_items": "order_items",
    "payments": "payments",
    "reviews": "reviews",
    "products": "products",
    "sellers": "sellers",
    "geolocation": "geolocation",
    "category_translation": "category_translation"
}

try:
    with engine.connect() as connection:
        print("MySQL Connected Successfully!")

    for filename, table_name in datasets.items():
        file_path = os.path.join(DATA_FOLDER, f"{filename}.csv")

        print(f"\nImporting {table_name}...")

        df = pd.read_csv(file_path)

        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="replace",
            index=False,
            chunksize=5000
        )

        print(f"Imported {len(df)} records into {table_name}")

    print("\nAll datasets imported successfully!")

except Exception as error:
    print("\nError:", error)

finally:
    engine.dispose()
