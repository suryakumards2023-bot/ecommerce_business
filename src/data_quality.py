import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")
REPORT_DIR = Path("reports")

REPORT_DIR.mkdir(exist_ok=True)


def assess_data_quality():

    csv_files = list(DATA_DIR.glob("*.csv"))

    if not csv_files:
        print("No CSV files found!")
        return

    quality_reports = []

    for file in csv_files:

        df = pd.read_csv(file, low_memory=False)

        print("\n" + "=" * 60)
        print("DATASET:", file.name)
        print("=" * 60)

        # Basic information
        rows, columns = df.shape

        # Missing values
        missing = df.isnull().sum()

        # Duplicate rows
        duplicates = df.duplicated().sum()

        # Duplicate column values
        duplicate_columns = df.nunique()

        # Data types
        data_types = df.dtypes.astype(str)

        print("Rows:", rows)
        print("Columns:", columns)
        print("Duplicate Rows:", duplicates)

        print("\nMissing Values:")
        print(missing[missing > 0])

        print("\nUnique Values:")
        print(duplicate_columns)

        # Dataset-level report
        quality_reports.append(
            {
                "dataset": file.name,
                "rows": rows,
                "columns": columns,
                "duplicate_rows": duplicates,
                "missing_cells": int(missing.sum()),
                "missing_percentage": round(missing.sum() / (rows * columns) * 100, 2),
            }
        )

    report = pd.DataFrame(quality_reports)

    report.to_csv(REPORT_DIR / "data_quality_summary.csv", index=False)

    print("\nDATA QUALITY SUMMARY")
    print(report.to_string(index=False))

    print("\nReport saved successfully!")


if __name__ == "__main__":
    assess_data_quality()
