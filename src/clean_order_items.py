
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_order_items():

    file_path = RAW_DIR / "olist_order_items_dataset.csv"

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # 3. Convert shipping limit date
    df["shipping_limit_date"] = pd.to_datetime(
        df["shipping_limit_date"],
        errors="coerce"
    )

    # 4. Convert price and freight value to numeric
    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )

    df["freight_value"] = pd.to_numeric(
        df["freight_value"],
        errors="coerce"
    )

    # 5. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 6. Check invalid prices
    print("\nInvalid Price Rows:", (df["price"] < 0).sum())
    print("Invalid Freight Rows:", (df["freight_value"] < 0).sum())

    # 7. Check duplicate order-item combinations
    duplicate_items = df.duplicated(
        subset=["order_id", "order_item_id"]
    ).sum()

    print("\nDuplicate Order-Item Combinations:", duplicate_items)

    # 8. Save cleaned dataset
    output_file = PROCESSED_DIR / "clean_order_items.csv"

    df.to_csv(output_file, index=False)

    print("\nCleaned Shape:", df.shape)
    print("Saved Successfully:", output_file)


if __name__ == "__main__":
    clean_order_items()
