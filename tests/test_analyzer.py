
import pandas as pd
import pytest

from data_quality_cli.analyzer import (
    get_dataset_info,
    analyze_missing_values,
    analyze_duplicates,
    get_column_types,
    calculate_completeness,
    load_csv,
)


def test_get_dataset_info():
    """Verify dataset dimensions for a populated DataFrame."""
    df = pd.DataFrame({
        "ID": [1, 2, 3],
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35],
    })

    result = get_dataset_info(df)

    assert result["rows"] == 3
    assert result["columns"] == 3
    assert result["total_cells"] == 9


def test_get_dataset_info_empty():
    """Verify dataset dimensions for an empty DataFrame."""
    df = pd.DataFrame(columns=["ID", "Name", "Age"])

    result = get_dataset_info(df)

    assert result["rows"] == 0
    assert result["columns"] == 3
    assert result["total_cells"] == 0

def test_analyze_missing_values():
    """Verify missing-value counts and percentages."""
    df = pd.DataFrame({
        "ID": [1, 2, 3, 4],
        "Name": ["Alice", None, "Charlie", "Diana"],
        "Age": [25, None, 35, None],
    })

    result = analyze_missing_values(df)

    assert result.loc["ID", "missing_count"] == 0
    assert result.loc["Name", "missing_count"] == 1
    assert result.loc["Age", "missing_count"] == 2

    assert result.loc["ID", "missing_percentage"] == 0.0
    assert result.loc["Name", "missing_percentage"] == 25.0
    assert result.loc["Age", "missing_percentage"] == 50.0


def test_analyze_missing_values_no_missing():
    """Verify results when no values are missing."""
    df = pd.DataFrame({
        "ID": [1, 2],
        "Name": ["Alice", "Bob"],
    })

    result = analyze_missing_values(df)

    assert (result["missing_count"] == 0).all()
    assert (result["missing_percentage"] == 0.0).all()


def test_analyze_missing_values_empty():
    """Verify that an empty DataFrame avoids division by zero."""
    df = pd.DataFrame(columns=["ID", "Name"])

    result = analyze_missing_values(df)

    assert (result["missing_count"] == 0).all()
    assert (result["missing_percentage"] == 0.0).all()

def test_analyze_duplicates():
    """Verify duplicate-row count and percentage."""
    df = pd.DataFrame({
        "ID": [1, 2, 2, 3, 3],
        "Name": ["Alice", "Bob", "Bob", "Charlie", "Charlie"],
    })

    result = analyze_duplicates(df)

    assert result["duplicate_count"] == 2
    assert result["duplicate_percentage"] == 40.0


def test_analyze_duplicates_no_duplicates():
    """Verify results when all rows are unique."""
    df = pd.DataFrame({
        "ID": [1, 2, 3],
        "Name": ["Alice", "Bob", "Charlie"],
    })

    result = analyze_duplicates(df)

    assert result["duplicate_count"] == 0
    assert result["duplicate_percentage"] == 0.0


def test_analyze_duplicates_empty():
    """Verify that an empty DataFrame avoids division by zero."""
    df = pd.DataFrame(columns=["ID", "Name"])

    result = analyze_duplicates(df)

    assert result["duplicate_count"] == 0
    assert result["duplicate_percentage"] == 0.0

def test_get_column_types():
    """Verify that column data types are correctly identified."""
    df = pd.DataFrame({
        "ID": pd.Series([1, 2], dtype="int64"),
        "Name": pd.Series(["Alice", "Bob"], dtype="str"),
        "Salary": pd.Series([55000.5, 65000.5], dtype="float64"),
        "Active": pd.Series([True, False], dtype="bool"),
    })

    result = get_column_types(df)

    assert result == {
        "ID": "int64",
        "Name": "str",
        "Salary": "float64",
        "Active": "bool",
    }


def test_calculate_completeness():
    """Verify completeness for a dataset with missing values."""
    df = pd.DataFrame({
        "ID": [1, 2, 3, 4],
        "Name": ["Alice", None, "Charlie", "Diana"],
        "Age": [25, None, 35, None],
    })

    result = calculate_completeness(df)

    assert result == 75.0


def test_calculate_completeness_no_missing():
    """Verify completeness for a fully populated dataset."""
    df = pd.DataFrame({
        "ID": [1, 2],
        "Name": ["Alice", "Bob"],
    })

    result = calculate_completeness(df)

    assert result == 100.0


def test_calculate_completeness_empty():
    """Verify completeness for an empty DataFrame."""
    df = pd.DataFrame(columns=["ID", "Name"])

    result = calculate_completeness(df)

    assert result == 0.0

def test_load_csv_valid(tmp_path):
    """Verify that a valid CSV file is loaded correctly."""
    file_path = tmp_path / "valid.csv"
    file_path.write_text(
        "ID,Name,Age\n1,Alice,25\n2,Bob,30\n",
        encoding="utf-8",
    )

    result = load_csv(file_path)

    assert isinstance(result, pd.DataFrame)
    assert result.shape == (2, 3)
    assert list(result.columns) == ["ID", "Name", "Age"]
    assert result.loc[0, "Name"] == "Alice"
    assert result.loc[1, "Age"] == 30


def test_load_csv_nonexistent(tmp_path):
    """Verify that a nonexistent file raises FileNotFoundError."""
    file_path = tmp_path / "nonexistent.csv"

    with pytest.raises(FileNotFoundError, match="File not found"):
        load_csv(file_path)


def test_load_csv_unsupported_extension(tmp_path):
    """Verify that non-CSV files are rejected."""
    file_path = tmp_path / "invalid.txt"
    file_path.write_text("ID,Name\n1,Alice\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Only CSV files are supported"):
        load_csv(file_path)


def test_load_csv_empty(tmp_path):
    """Verify that an empty CSV file is rejected."""
    file_path = tmp_path / "empty.csv"
    file_path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="The CSV file is empty"):
        load_csv(file_path)


def test_load_csv_headers_only(tmp_path):
    """Verify that a CSV file without data rows is rejected."""
    file_path = tmp_path / "headers_only.csv"
    file_path.write_text("ID,Name,Age\n", encoding="utf-8")

    with pytest.raises(ValueError, match="The CSV file contains no data rows"):
        load_csv(file_path)


def test_load_csv_malformed(tmp_path):
    """Verify that malformed CSV data is rejected."""
    file_path = tmp_path / "malformed.csv"
    file_path.write_text(
        "ID,Name,Age\n1,Alice,25\n2,Bob,30,Extra\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="The CSV file contains malformed data"):
        load_csv(file_path)
