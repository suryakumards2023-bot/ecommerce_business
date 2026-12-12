
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_payments():

    file_path = RAW_DIR / "olist_order_payments_dataset.csv"

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # 3. Standardize payment type
    df["payment_type"] = (
        df["payment_type"].str.lower()
    )

    # 4. Convert payment value to numeric
    df["payment_value"] = pd.to_numeric(
        df["payment_value"],
        errors="coerce"
    )

    # 5. Convert installments to numeric
    df["payment_installments"] = pd.to_numeric(
        df["payment_installments"],
        errors="coerce"
    )

    # 6. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 7. Check invalid payment values
    print(
        "\nInvalid Payment Values:",
        (df["payment_value"] < 0).sum()
    )

    print(
        "Invalid Installments:",
        (df["payment_installments"] <= 0).sum()
    )

    # 8. Save cleaned dataset
    output_file = PROCESSED_DIR / "clean_payments.csv"

    df.to_csv(output_file, index=False)

    print("\nCleaned Shape:", df.shape)
    print("Saved Successfully:", output_file)


if __name__ == "__main__":
    clean_payments()
