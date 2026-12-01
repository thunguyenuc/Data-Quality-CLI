from pathlib import Path

import pandas as pd



def load_csv(file_path: str | Path) -> pd.DataFrame:
    """Load a CSV file into a Pandas DataFrame."""
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported.")

    try:
        df = pd.read_csv(path)

    except pd.errors.EmptyDataError as error:
        raise ValueError("The CSV file is empty.") from error

    except pd.errors.ParserError as error:
        raise ValueError("The CSV file contains malformed data.") from error

    except UnicodeDecodeError as error:
        raise ValueError("Unable to decode the CSV file.") from error

    if df.empty:
        raise ValueError("The CSV file contains no data rows.")

    return df

def get_dataset_info(df: pd.DataFrame) -> dict:
    """Return the dimensions of the dataset."""
    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "total_cells": df.size,
    }

def analyze_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate missing-value counts and percentages."""
    missing_counts = df.isna().sum()

    if len(df) == 0:
        missing_percentages = missing_counts.astype(float)
    else:
        missing_percentages = (missing_counts / len(df)) * 100

    return pd.DataFrame({
        "missing_count": missing_counts,
        "missing_percentage": missing_percentages.round(2),
    })

def analyze_duplicates(df: pd.DataFrame) -> dict:
    """Calculate duplicate-row counts and percentages."""
    duplicate_count = int(df.duplicated().sum())

    if len(df) == 0:
        duplicate_percentage = 0.0
    else:
        duplicate_percentage = (duplicate_count / len(df)) * 100

    return {
        "duplicate_count": duplicate_count,
        "duplicate_percentage": round(duplicate_percentage, 2),
    }

def get_column_types(df: pd.DataFrame) -> dict:
    """Return the data type of each column."""
    return df.dtypes.astype(str).to_dict()

def calculate_completeness(df: pd.DataFrame) -> float:
    """Calculate the percentage of non-missing cells."""
    total_cells = df.size

    if total_cells == 0:
        return 0.0

    missing_cells = df.isna().sum().sum()
    completeness = ((total_cells - missing_cells) / total_cells) * 100

    return round(float(completeness), 2)

def analyze_dataset(df: pd.DataFrame) -> dict:
    """Generate a complete data quality analysis."""
    return {
        "dataset_info": get_dataset_info(df),
        "missing_values": analyze_missing_values(df),
        "duplicates": analyze_duplicates(df),
        "column_types": get_column_types(df),
        "completeness": calculate_completeness(df),
    }
