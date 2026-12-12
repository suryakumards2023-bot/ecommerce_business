
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_products():

    file_path = RAW_DIR / "olist_products_dataset.csv"

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Standardize text columns
    text_columns = df.select_dtypes(include=["object"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # 3. Standardize product category
    df["product_category_name"] = (
        df["product_category_name"].str.lower()
    )

    # 4. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 5. Check duplicate product IDs
    print(
        "\nDuplicate Product IDs:",
        df["product_id"].duplicated().sum()
    )

    # 6. Save cleaned dataset
    output_file = PROCESSED_DIR / "clean_products.csv"

    df.to_csv(output_file, index=False)

    print("\nCleaned Shape:", df.shape)
    print("Saved Successfully:", output_file)


if __name__ == "__main__":
    clean_products()
