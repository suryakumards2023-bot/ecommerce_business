
import pandas as pd
from pathlib import Path

PROCESSED_DIR = Path("data/processed")
REPORT_DIR = Path("reports")

REPORT_DIR.mkdir(parents=True, exist_ok=True)

DATASETS = [
    "clean_orders.csv",
    "clean_customers.csv",
    "clean_sellers.csv",
    "clean_products.csv",
    "clean_order_items.csv",
    "clean_payments.csv",
    "clean_reviews.csv",
    "clean_geolocation.csv",
    "clean_category_translation.csv"
]


def validate_datasets():

    validation_results = []

    for filename in DATASETS:

        file_path = PROCESSED_DIR / filename

        print("\n" + "=" * 60)
        print("VALIDATING:", filename)
        print("=" * 60)

        if not file_path.exists():

            print("STATUS: FILE NOT FOUND")

            validation_results.append({
                "dataset": filename,
                "status": "FILE NOT FOUND",
                "rows": 0,
                "columns": 0,
                "missing_cells": 0,
                "duplicate_rows": 0
            })

            continue

        try:
            df = pd.read_csv(file_path, low_memory=False)

            rows, columns = df.shape

            missing = int(df.isnull().sum().sum())
            duplicates = int(df.duplicated().sum())

            print("Rows:", rows)
            print("Columns:", columns)
            print("Missing Cells:", missing)
            print("Duplicate Rows:", duplicates)

            print("\nMissing Values by Column:")
            print(df.isnull().sum()[df.isnull().sum() > 0])

            validation_results.append({
                "dataset": filename,
                "status": "READ SUCCESSFULLY",
                "rows": rows,
                "columns": columns,
                "missing_cells": missing,
                "duplicate_rows": duplicates
            })

        except Exception as error:

            print("ERROR:", error)

            validation_results.append({
                "dataset": filename,
                "status": "READ ERROR",
                "rows": 0,
                "columns": 0,
                "missing_cells": 0,
                "duplicate_rows": 0
            })

    # Create final validation report
    report = pd.DataFrame(validation_results)

    output_file = REPORT_DIR / "final_validation_report.csv"

    report.to_csv(output_file, index=False)

    print("\n" + "=" * 60)
    print("FINAL VALIDATION SUMMARY")
    print("=" * 60)

    print(report.to_string(index=False))

    print("\nReport saved:", output_file)


if __name__ == "__main__":
    validate_datasets()
