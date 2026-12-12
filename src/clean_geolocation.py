
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_geolocation():

    file_path = RAW_DIR / "olist_geolocation_dataset.csv"

    df = pd.read_csv(file_path)

    print("Original Shape:", df.shape)

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Remove extra spaces from text columns
    text_columns = df.select_dtypes(include=["object"]).columns

    for column in text_columns:
        df[column] = df[column].str.strip()

    # 3. Standardize city and state
    df["geolocation_city"] = (
        df["geolocation_city"].str.lower()
    )

    df["geolocation_state"] = (
        df["geolocation_state"].str.upper()
    )

    # 4. Convert latitude and longitude to numeric
    df["geolocation_lat"] = pd.to_numeric(
        df["geolocation_lat"],
        errors="coerce"
    )

    df["geolocation_lng"] = pd.to_numeric(
        df["geolocation_lng"],
        errors="coerce"
    )

    # 5. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 6. Check invalid coordinates
    invalid_coordinates = (
        ~df["geolocation_lat"].between(-90, 90)
        | ~df["geolocation_lng"].between(-180, 180)
    )

    print(
        "\nInvalid Coordinate Rows:",
        invalid_coordinates.sum()
    )

    # 7. Save cleaned dataset
    output_file = PROCESSED_DIR / "clean_geolocation.csv"

    df.to_csv(output_file, index=False)

    print("\nCleaned Shape:", df.shape)
    print("Saved Successfully:", output_file)


if __name__ == "__main__":
    clean_geolocation()
