
import argparse

from .analyzer import load_csv, analyze_dataset


def print_report(
    report: dict,
    file_path: str,
    args: argparse.Namespace
) -> None:
    """Display a formatted data quality report."""

    show_all = not any([
        args.missing,
        args.duplicates,
        args.types,
        args.completeness,
    ])

    print("=" * 50)
    print("DATA QUALITY REPORT")
    print("=" * 50)
    print(f"File: {file_path}")

    # Dataset overview
    info = report["dataset_info"]

    print("\nDATASET OVERVIEW")
    print("-" * 50)
    print(f"Rows: {info['rows']}")
    print(f"Columns: {info['columns']}")
    print(f"Total cells: {info['total_cells']}")

    # Missing values
    if show_all or args.missing:
        missing = report["missing_values"]

        print("\nMISSING VALUES")
        print("-" * 50)
        print(f"Total missing values: {missing['missing_count'].sum()}")

        for column, row in missing.iterrows():
            print(
                f"{column}: {int(row['missing_count'])} "
                f"({row['missing_percentage']:.2f}%)"
            )

    # Duplicate rows
    if show_all or args.duplicates:
        duplicates = report["duplicates"]

        print("\nDUPLICATE ROWS")
        print("-" * 50)
        print(f"Duplicate count: {duplicates['duplicate_count']}")
        print(
            f"Duplicate percentage: "
            f"{duplicates['duplicate_percentage']:.2f}%"
        )

    # Column data types
    if show_all or args.types:
        print("\nCOLUMN DATA TYPES")
        print("-" * 50)

        for column, dtype in report["column_types"].items():
            print(f"{column}: {dtype}")

    # Overall completeness
    if show_all or args.completeness:
        print("\nOVERALL COMPLETENESS")
        print("-" * 50)
        print(f"Completeness: {report['completeness']:.2f}%")

    print("=" * 50)


def main() -> None:
    """Run the Data Quality CLI application."""
    parser = argparse.ArgumentParser(
        description="Analyze CSV files for common data quality issues."
    )

    parser.add_argument(
        "file_path",
        help="Path to the CSV file to analyze."
    )

    parser.add_argument(
        "--missing",
        action="store_true",
        help="Display missing-value analysis."
    )

    parser.add_argument(
        "--duplicates",
        action="store_true",
        help="Display duplicate-row analysis."
    )

    parser.add_argument(
        "--types",
        action="store_true",
        help="Display column data types."
    )

    parser.add_argument(
        "--completeness",
        action="store_true",
        help="Display overall data completeness."
    )

    args = parser.parse_args()

    df = load_csv(args.file_path)
    report = analyze_dataset(df)

    print_report(report, args.file_path, args)
