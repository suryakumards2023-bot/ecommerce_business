
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_category_translation():

    file_path = RAW_DIR / "product_category_name_translation.csv"

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # 3. Standardize Portuguese category names
    df["product_category_name"] = (
        df["product_category_name"].str.lower()
    )

    # 4. Standardize English category names
    df["product_category_name_english"] = (
        df["product_category_name_english"].str.lower()
    )

    # 5. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 6. Check duplicate category names
    print(
        "\nDuplicate Portuguese Categories:",
        df["product_category_name"].duplicated().sum()
    )

    # 7. Save cleaned dataset
    output_file = (
        PROCESSED_DIR / "clean_category_translation.csv"
    )

    df.to_csv(output_file, index=False)

    print("\nCleaned Shape:", df.shape)
    print("Saved Successfully:", output_file)


if __name__ == "__main__":
    clean_category_translation()
