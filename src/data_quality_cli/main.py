
import argparse
import sys

from pathlib import Path
from .analyzer import load_csv, analyze_dataset

def format_report(
    report: dict,
    file_path: str,
    args: argparse.Namespace
) -> str:
    """Generate a formatted data quality report."""

    show_all = not any([
        args.missing,
        args.duplicates,
        args.types,
        args.completeness,
    ])

    lines = []

    lines.append("=" * 50)
    lines.append("DATA QUALITY REPORT")
    lines.append("=" * 50)
    lines.append(f"File: {file_path}")

    # Dataset overview
    info = report["dataset_info"]

    lines.append("\nDATASET OVERVIEW")
    lines.append("-" * 50)
    lines.append(f"Rows: {info['rows']}")
    lines.append(f"Columns: {info['columns']}")
    lines.append(f"Total cells: {info['total_cells']}")

    # Missing values
    if show_all or args.missing:
        missing = report["missing_values"]

        lines.append("\nMISSING VALUES")
        lines.append("-" * 50)
        lines.append(
            f"Total missing values: {missing['missing_count'].sum()}"
        )

        for column, row in missing.iterrows():
            lines.append(
                f"{column}: {int(row['missing_count'])} "
                f"({row['missing_percentage']:.2f}%)"
            )

    # Duplicate rows
    if show_all or args.duplicates:
        duplicates = report["duplicates"]

        lines.append("\nDUPLICATE ROWS")
        lines.append("-" * 50)
        lines.append(
            f"Duplicate count: {duplicates['duplicate_count']}"
        )
        lines.append(
            f"Duplicate percentage: "
            f"{duplicates['duplicate_percentage']:.2f}%"
        )

    # Column data types
    if show_all or args.types:
        lines.append("\nCOLUMN DATA TYPES")
        lines.append("-" * 50)

        for column, dtype in report["column_types"].items():
            lines.append(f"{column}: {dtype}")

    # Overall completeness
    if show_all or args.completeness:
        lines.append("\nOVERALL COMPLETENESS")
        lines.append("-" * 50)
        lines.append(
            f"Completeness: {report['completeness']:.2f}%"
        )

    lines.append("=" * 50)

    return "\n".join(lines)

def save_report(report_text: str, output_path: str) -> None:
    """Save a formatted report to a text file."""
    path = Path(output_path)

    if path.suffix.lower() != ".txt":
        raise ValueError("Output file must have a .txt extension.")

    with path.open("x", encoding="utf-8") as file:
        file.write(report_text + "\n")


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

    parser.add_argument(
        "--output",
        type=str,
        help="Save the report to a .txt file."
    )

    args = parser.parse_args()

    try:
        df = load_csv(args.file_path)
        report = analyze_dataset(df)

        formatted_report = format_report(report, args.file_path, args)

        if args.output is not None:
            save_report(formatted_report, args.output)
            print(f"Report successfully saved to: {args.output}")
        else:
            print(formatted_report)

    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)