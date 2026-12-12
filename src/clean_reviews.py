
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_reviews():

    file_path = RAW_DIR / "olist_order_reviews_dataset.csv"

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # 3. Convert review creation date
    df["review_creation_date"] = pd.to_datetime(
        df["review_creation_date"],
        errors="coerce"
    )

    # 4. Convert review answer timestamp
    df["review_answer_timestamp"] = pd.to_datetime(
        df["review_answer_timestamp"],
        errors="coerce"
    )

    # 5. Convert review score to numeric
    df["review_score"] = pd.to_numeric(
        df["review_score"],
        errors="coerce"
    )

    # 6. Check invalid review scores
    print(
        "\nInvalid Review Scores:",
        (~df["review_score"].between(1, 5)).sum()
    )

    # 7. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 8. Check duplicate review IDs
    print(
        "\nDuplicate Review IDs:",
        df["review_id"].duplicated().sum()
    )

    # 9. Save cleaned dataset
    output_file = PROCESSED_DIR / "clean_reviews.csv"

    df.to_csv(output_file, index=False)

    print("\nCleaned Shape:", df.shape)
    print("Saved Successfully:", output_file)


if __name__ == "__main__":
    clean_reviews()
