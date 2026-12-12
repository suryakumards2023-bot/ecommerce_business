import pandas as pd
from pathlib import Path

# Dataset directory
DATA_DIR = Path("data/raw")


def inspect_datasets():

    csv_files = list(DATA_DIR.glob("*.csv"))

    if not csv_files:
        print("No CSV files found in data/raw!")
        return

    print(f"Total CSV files found: {len(csv_files)}")

    for file in csv_files:

        print("\n" + "=" * 60)
        print(f"DATASET: {file.name}")
        print("=" * 60)

        try:
            df = pd.read_csv(file, low_memory=False)

            print("Shape:", df.shape)

            print("\nColumn Names:")
            print(df.columns.tolist())

            print("\nData Types:")
            print(df.dtypes)

            print("\nMissing Values:")
            print(df.isnull().sum())

            print("\nDuplicate Rows:", df.duplicated().sum())

            print("\nFirst 5 Records:")
            print(df.head())

        except Exception as error:
            print(f"Error reading {file.name}: {error}")


if __name__ == "__main__":
    inspect_datasets()
