
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_sellers():

    file_path = RAW_DIR / "olist_sellers_dataset.csv"

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # 3. Standardize seller city
    df["seller_city"] = df["seller_city"].str.lower()

    # 4. Standardize seller state
    df["seller_state"] = df["seller_state"].str.upper()

    # 5. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 6. Check duplicate seller IDs
    print(
        "\nDuplicate Seller IDs:",
        df["seller_id"].duplicated().sum()
    )

    # 7. Save cleaned dataset
    output_file = PROCESSED_DIR / "clean_sellers.csv"

    df.to_csv(output_file, index=False)

    print("\nCleaned Shape:", df.shape)
    print("Saved Successfully:", output_file)


if __name__ == "__main__":
    clean_sellers()
