
import argparse
import subprocess
import sys

import pandas as pd
import pytest

from data_quality_cli.analyzer import analyze_dataset
from data_quality_cli.main import format_report, save_report

def test_format_report_complete():
    """Verify that the complete report contains all sections."""
    df = pd.DataFrame({
        "ID": [1, 2],
        "Name": ["Alice", None],
    })

    report = analyze_dataset(df)

    args = argparse.Namespace(
        missing=False,
        duplicates=False,
        types=False,
        completeness=False,
    )

    result = format_report(report, "sample.csv", args)

    assert "DATASET OVERVIEW" in result
    assert "Rows: 2" in result
    assert "Columns: 2" in result
    assert "MISSING VALUES" in result
    assert "Total missing values: 1" in result
    assert "DUPLICATE ROWS" in result
    assert "COLUMN DATA TYPES" in result
    assert "OVERALL COMPLETENESS" in result
    assert "Completeness: 75.00%" in result

def test_format_report_filtered():
    """Verify that only selected analysis sections are displayed."""
    df = pd.DataFrame({
        "ID": [1, 2],
        "Name": ["Alice", None],
    })

    report = analyze_dataset(df)

    args = argparse.Namespace(
        missing=True,
        duplicates=False,
        types=False,
        completeness=False,
    )

    result = format_report(report, "sample.csv", args)

    assert "DATASET OVERVIEW" in result
    assert "MISSING VALUES" in result
    assert "DUPLICATE ROWS" not in result
    assert "COLUMN DATA TYPES" not in result
    assert "OVERALL COMPLETENESS" not in result

def test_save_report(tmp_path):
    """Verify that a report is saved with the correct content."""
    output_path = tmp_path / "report.txt"

    save_report("Test data quality report", str(output_path))

    assert output_path.is_file()
    assert output_path.read_text(encoding="utf-8") == (
        "Test data quality report\n"
    )

def test_save_report_existing_file(tmp_path):
    """Verify that existing reports cannot be overwritten."""
    output_path = tmp_path / "report.txt"
    output_path.write_text("Original report", encoding="utf-8")

    with pytest.raises(FileExistsError):
        save_report("New report", str(output_path))

    assert output_path.read_text(encoding="utf-8") == "Original report"

def test_save_report_invalid_extension(tmp_path):
    """Verify that unsupported output extensions are rejected."""
    output_path = tmp_path / "report.csv"

    with pytest.raises(ValueError, match="Output file must have a .txt extension"):
        save_report("Test report", str(output_path))

    assert not output_path.exists()

def test_cli_valid_input(tmp_path):
    """Verify successful CLI execution with a valid CSV file."""
    file_path = tmp_path / "valid.csv"
    file_path.write_text(
        "ID,Name\n1,Alice\n2,Bob\n",
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from data_quality_cli import main; main()",
            str(file_path),
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert "DATA QUALITY REPORT" in result.stdout
    assert "Completeness: 100.00%" in result.stdout
    assert result.stderr == ""

def test_cli_invalid_input(tmp_path):
    """Verify graceful CLI error handling for a missing file."""
    file_path = tmp_path / "nonexistent.csv"

    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from data_quality_cli import main; main()",
            str(file_path),
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1
    assert "Error:" in result.stderr
    assert "File not found" in result.stderr
    assert "Traceback" not in result.stderr

def test_cli_export(tmp_path):
    """Verify successful report export through the CLI."""
    file_path = tmp_path / "valid.csv"
    output_path = tmp_path / "report.txt"

    file_path.write_text(
        "ID,Name\n1,Alice\n2,Bob\n",
        encoding="utf-8",
    )

    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from data_quality_cli import main; main()",
            str(file_path),
            "--output",
            str(output_path),
        ],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert "Report successfully saved to:" in result.stdout
    assert output_path.is_file()
    assert "Completeness: 100.00%" in output_path.read_text(
        encoding="utf-8"
    )