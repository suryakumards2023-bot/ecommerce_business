
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_orders():

    file_path = RAW_DIR / "olist_orders_dataset.csv"

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Convert date columns
    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    # 3. Standardize order status
    df["order_status"] = (
        df["order_status"]
        .astype("string")
        .str.strip()
        .str.lower()
    )

    # 4. Check primary key
    duplicate_order_ids = df["order_id"].duplicated().sum()

    print("Duplicate order IDs:", duplicate_order_ids)

    # Do not delete duplicate IDs without investigating.
    # The orders table should have one row per order.

    # 5. Create delivery time feature
    df["delivery_days"] = (
        df["order_delivered_customer_date"]
        - df["order_purchase_timestamp"]
    ).dt.total_seconds() / 86400

    # 6. Create delivery delay feature
    df["delivery_delay_days"] = (
        df["order_delivered_customer_date"]
        - df["order_estimated_delivery_date"]
    ).dt.total_seconds() / 86400

    
    # 7. Create delivery status
    df["delivery_status"] = "not_delivered"

    valid_delivery = (
        df["order_status"].eq("delivered")
        & df["order_delivered_customer_date"].notna()
        & df["order_estimated_delivery_date"].notna()
    )

    df.loc[valid_delivery, "delivery_status"] = "on_time"

    df.loc[
        valid_delivery & (df["delivery_delay_days"] > 0),
        "delivery_status"
    ] = "late"


    # 8. Save processed data
    output_file = PROCESSED_DIR / "clean_orders.csv"

    df.to_csv(output_file, index=False)

    print("Cleaned Shape:", df.shape)
    print("Saved:", output_file)


if __name__ == "__main__":
    clean_orders()
