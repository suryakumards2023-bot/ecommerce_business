
import pandas as pd
from pathlib import Path
from sqlalchemy import text

from database_connection import engine

PROCESSED_DIR = Path("data/processed")

DATASETS = {
    "clean_orders.csv": "orders",
    "clean_customers.csv": "customers",
    "clean_sellers.csv": "sellers",
    "clean_products.csv": "products",
    "clean_order_items.csv": "order_items",
    "clean_payments.csv": "payments",
    "clean_reviews.csv": "reviews",
    "clean_geolocation.csv": "geolocation",
    "clean_category_translation.csv": "category_translation"
}


def load_datasets():

    for filename, table_name in DATASETS.items():

        file_path = PROCESSED_DIR / filename

        print("\n" + "=" * 55)
        print("Loading:", filename)
        print("=" * 55)

        if not file_path.exists():
            print("File not found:", file_path)
            continue

        try:
            df = pd.read_csv(file_path, low_memory=False)

            print("CSV Rows:", len(df))

            # Load CSV into PostgreSQL
            df.to_sql(
                name=table_name,
                con=engine,
                if_exists="replace",
                index=False,
                chunksize=10000
            )

            print("Table created:", table_name)
            print("Rows loaded:", len(df))

        except Exception as error:
            print("Error loading", filename)
            print(error)

    print("\nDATA LOADING PROCESS COMPLETED!")


def verify_tables():

    print("\n" + "=" * 55)
    print("POSTGRESQL TABLE VERIFICATION")
    print("=" * 55)

    with engine.connect() as connection:

        for table_name in DATASETS.values():

            result = connection.execute(
                text(f'SELECT COUNT(*) FROM "{table_name}"')
            )

            count = result.scalar()

            print(f"{table_name}: {count} rows")


if __name__ == "__main__":
    load_datasets()
    verify_tables()
