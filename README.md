
# Data Quality Checker CLI

## Overview

Data Quality Checker CLI is a Python command-line application designed to identify common data quality issues in CSV datasets. It helps data analysts, students, and other users evaluate the quality of their data before performing analysis, creating visualizations, or generating reports.

The application generates a structured data quality report without modifying the original dataset.

## Features

- Load and validate CSV files.
- Report dataset dimensions and total cell count.
- Detect missing values by column.
- Calculate missing-value counts and percentages.
- Identify duplicate rows and calculate duplicate percentages.
- Identify column data types.
- Calculate overall data completeness.
- Display complete or customized data quality reports.
- Export reports to text files.
- Prevent accidental overwriting of existing reports.
- Provide readable error messages for common input and output errors.

## Technologies

- Python 3.12
- pandas
- argparse
- uv
- pytest
- Git and GitHub
- GitHub Actions

## Installation

### Prerequisites

- Git
- uv

Installation instructions for uv are available at:
https://docs.astral.sh/uv/getting-started/installation/

### Clone the Repository

```bash
git clone https://github.com/thunguyenuc/Data-Quality-CLI.git
cd Data-Quality-CLI
```

### Set Up the Environment

```bash
uv python install 3.12
uv sync --locked
```

The uv package manager creates a virtual environment and installs the required project dependencies.

### Verify Installation

```bash
uv run data-quality-cli --help
```

This command displays the available command-line arguments and options.

## Usage

### Basic Syntax

```bash
uv run data-quality-cli <file_path> [options]
```

The file path must point to an existing CSV file containing at least one data row.

### Command-Line Options

| Argument | Description |
|---|---|
| `file_path` | Required path to the CSV dataset. |
| `--missing` | Display missing-value analysis. |
| `--duplicates` | Display duplicate-row analysis. |
| `--types` | Display column data types. |
| `--completeness` | Display overall data completeness. |
| `--output` | Save the report to a `.txt` file. |
| `-h`, `--help` | Display the help menu. |

When no analysis flags are provided, the application displays the complete data quality report.

Multiple analysis flags can be combined. The dataset overview is always included.

## Usage Examples

### Example 1: Evaluate a Dataset Before Analysis

A data analyst wants to identify potential data quality issues before using an employee dataset for reporting.

```bash
uv run data-quality-cli data/sample_data.csv
```

Expected output:

```text
==================================================
DATA QUALITY REPORT
==================================================
File: data/sample_data.csv

DATASET OVERVIEW
--------------------------------------------------
Rows: 10
Columns: 5
Total cells: 50

MISSING VALUES
--------------------------------------------------
Total missing values: 4
ID: 0 (0.00%)
Name: 1 (10.00%)
Age: 1 (10.00%)
Department: 1 (10.00%)
Salary: 1 (10.00%)

DUPLICATE ROWS
--------------------------------------------------
Duplicate count: 1
Duplicate percentage: 10.00%

COLUMN DATA TYPES
--------------------------------------------------
ID: int64
Name: str
Age: float64
Department: str
Salary: float64

OVERALL COMPLETENESS
--------------------------------------------------
Completeness: 92.00%
==================================================
```

### Example 2: Identify Records That Require Data Cleaning

A user wants to focus on missing values and duplicate records before cleaning a dataset.

```bash
uv run data-quality-cli data/sample_data.csv --missing --duplicates
```

Expected output:

```text
==================================================
DATA QUALITY REPORT
==================================================
File: data/sample_data.csv

DATASET OVERVIEW
--------------------------------------------------
Rows: 10
Columns: 5
Total cells: 50

MISSING VALUES
--------------------------------------------------
Total missing values: 4
ID: 0 (0.00%)
Name: 1 (10.00%)
Age: 1 (10.00%)
Department: 1 (10.00%)
Salary: 1 (10.00%)

DUPLICATE ROWS
--------------------------------------------------
Duplicate count: 1
Duplicate percentage: 10.00%
==================================================
```

### Example 3: Export a Report for Documentation

A data analyst wants to save a data quality report for future reference or share it with a project team.

```bash
uv run data-quality-cli data/sample_data.csv --output quality_report.txt
```

Expected terminal output:

```text
Report successfully saved to: quality_report.txt
```

The complete report is saved in `quality_report.txt` instead of being displayed in the terminal.

The destination file must not already exist.

## Data Quality Metrics

| Metric | Calculation |
|---|---|
| Total cells | Number of rows multiplied by number of columns |
| Missing-value percentage | Missing values in a column divided by total rows, multiplied by 100 |
| Duplicate percentage | Duplicate rows divided by total rows, multiplied by 100 |
| Overall completeness | Non-missing cells divided by total cells, multiplied by 100 |

Duplicate detection considers identical full rows and excludes the first occurrence from the duplicate count.

Missing values are identified using pandas' default missing-value handling.

Column data types are inferred by pandas when the CSV file is loaded.

## Error Handling

The application provides readable error messages for common problems, including:

- Nonexistent input files.
- Unsupported input file extensions.
- Empty CSV files.
- CSV files containing headers but no data rows.
- Malformed CSV files detected by pandas.
- Unsupported output file extensions.
- Existing output files.
- Nonexistent output directories.

For example:

```bash
uv run data-quality-cli data/nonexistent.csv
```

Expected output:

```text
Error: File not found: data/nonexistent.csv
```

### Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | Successful execution |
| 1 | Input, output, or processing error handled by the application |
| 2 | Invalid or missing command-line arguments |

## Project Structure

```text
Data-Quality-CLI/
├── .github/
│   └── workflows/
│       └── tests.yml
├── data/
│   └── sample_data.csv
├── src/
│   └── data_quality_cli/
│       ├── __init__.py
│       ├── analyzer.py
│       └── main.py
├── tests/
│   ├── test_analyzer.py
│   └── test_cli.py
├── .gitignore
├── .python-version
├── AGENTS.md
├── AI_USAGE.md
├── pyproject.toml
├── README.md
└── uv.lock
```

### Main Components

- `analyzer.py`: CSV loading, validation, and data quality calculations.
- `main.py`: Command-line arguments, report formatting, export, and error handling.
- `test_analyzer.py`: Automated tests for the analytical functions and CSV validation.
- `test_cli.py`: Automated tests for report formatting, export, and CLI functionality.
- `sample_data.csv`: Synthetic employee dataset containing intentional missing values and duplicate records.
- `AGENTS.md`: Instructions for future AI coding agents.
- `AI_USAGE.md`: Documentation of AI assistance, verification, mistakes, and lessons learned.

## Automated Testing

Run the complete test suite:

```bash
uv run pytest -v
```

The project contains 26 automated tests covering:

- Dataset dimensions.
- Missing-value analysis.
- Duplicate-row analysis.
- Column data types.
- Overall completeness.
- CSV loading and validation.
- Report formatting.
- Report export and overwrite protection.
- Command-line functionality.

## Continuous Integration

GitHub Actions automatically executes the test suite whenever changes are pushed to the main branch or a pull request targets the main branch.

The workflow uses an Ubuntu runner, Python 3.12, and uv to install project dependencies and execute pytest.

Workflow results are available at:

https://github.com/thunguyenuc/Data-Quality-CLI/actions

## Limitations

- Only CSV input files are supported.
- Reports can only be exported as `.txt` files.
- Existing report files cannot be overwritten.
- Missing output directories are not automatically created.
- Duplicate detection is limited to identical full rows.
- Data type identification relies on pandas' automatic inference.
- Malformed CSV detection depends on pandas' parsing behavior.
- The application identifies data quality issues but does not automatically clean or modify datasets.
- Analysis flags control which results are displayed rather than which calculations are performed.
- Overall completeness measures missing data rather than every dimension of data quality.
- Large datasets may require significant memory because the CSV file is loaded into a DataFrame.

## Future Improvements

Potential improvements include:

- Supporting additional input and output formats.
- Detecting invalid values and inconsistent data formats.
- Supporting duplicate detection based on selected columns.
- Implementing configurable data validation rules.
- Measuring automated test coverage.
- Improving support for large datasets.

## Project Status

The core application, report export functionality, automated tests, and continuous integration workflow have been implemented and verified.

This project was developed as a final assessment project. AI assistance and development decisions are documented in `AI_USAGE.md`.
