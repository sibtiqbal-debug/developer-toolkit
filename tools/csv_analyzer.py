
"""A lightweight CSV analysis utility."""

import csv
import argparse
from pathlib import Path
from collections import Counter


def analyze_csv(file_path):
    """Analyze a CSV file and return useful statistics."""

    path = Path(file_path)

    if not path.exists() or not path.is_file():
        raise FileNotFoundError("CSV file not found.")

    if path.suffix.lower() != ".csv":
        raise ValueError("File must have a .csv extension.")

    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("CSV file is empty or has no headers.")

        headers = reader.fieldnames
        rows = list(reader)

    if any(None in row for row in rows):
        raise ValueError("CSV contains rows with extra columns.")

    missing = {
        column: sum(
            1 for row in rows
            if row.get(column) is None or not row[column].strip()
        )
        for column in headers
    }

    duplicates = len(rows) - len({
        tuple(row.get(column) for column in headers)
        for row in rows
    })

    numeric_stats = {}

    for column in headers:
        values = []

        for row in rows:
            try:
                value = row[column].strip()
                if value:
                    values.append(float(value))
            except (ValueError, AttributeError):
                continue

        if values:
            numeric_stats[column] = {
                "count": len(values),
                "minimum": min(values),
                "maximum": max(values),
                "average": sum(values) / len(values),
            }

    return {
        "rows": len(rows),
        "columns": len(headers),
        "column_names": headers,
        "missing_values": missing,
        "duplicate_rows": duplicates,
        "numeric_statistics": numeric_stats,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Analyze CSV files."
    )
    parser.add_argument("file", help="Path to CSV file")
    args = parser.parse_args()

    try:
        result = analyze_csv(args.file)

        print(f"Rows: {result['rows']}")
        print(f"Columns: {result['columns']}")
        print(f"Column names: {result['column_names']}")
        print(f"Missing values: {result['missing_values']}")
        print(f"Duplicate rows: {result['duplicate_rows']}")
        print("Numeric statistics:")

        for column, stats in result["numeric_statistics"].items():
            print(f"{column}: {stats}")

    except (ValueError, FileNotFoundError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
