
# AGENTS.md

## Project Purpose

Data Quality Checker CLI is a Python command-line application that analyzes CSV datasets for common data quality issues.

The application provides dataset dimensions, missing-value analysis, duplicate-row detection, column data types, overall completeness, and text report export.

The primary goals are accuracy, usability, maintainability, and reproducibility.

## Development Environment

- Python 3.12
- uv for dependency and environment management
- pandas for data analysis
- argparse for command-line argument parsing
- pytest for automated testing
- GitHub Actions for continuous integration

Use uv for all project-related Python commands and dependency management.

Do not introduce additional dependencies unless they are necessary and justified.

## Setup Instructions

Run the following commands from the repository root:

```bash
uv python install 3.12
uv sync --locked
```

To verify the installation:

```bash
uv run data-quality-cli --help
```

## Running the Application

Run a complete data quality analysis:

```bash
uv run data-quality-cli data/sample_data.csv
```

Run selected analysis categories:

```bash
uv run data-quality-cli data/sample_data.csv --missing --duplicates
```

Export a report:

```bash
uv run data-quality-cli data/sample_data.csv --output quality_report.txt
```

The output file must not already exist.

## Running Tests

Execute the complete test suite:

```bash
uv run pytest -v
```

Run analyzer tests:

```bash
uv run pytest tests/test_analyzer.py -v
```

Run CLI tests:

```bash
uv run pytest tests/test_cli.py -v
```

The existing test suite contains 26 automated tests. All existing tests should continue to pass after changes are made.

Add meaningful tests when introducing new functionality or correcting defects.

Do not remove or weaken existing tests merely to make an implementation pass.

## Project File Map

| File or Directory | Responsibility |
|---|---|
| `src/data_quality_cli/analyzer.py` | CSV loading, input validation, and data quality calculations |
| `src/data_quality_cli/main.py` | CLI arguments, report formatting, export, and error handling |
| `src/data_quality_cli/__init__.py` | Exposes the CLI entry function |
| `tests/test_analyzer.py` | Tests for analytical functions and CSV validation |
| `tests/test_cli.py` | Tests for report formatting, export, and CLI functionality |
| `data/sample_data.csv` | Synthetic dataset for demonstrations and verification |
| `.github/workflows/tests.yml` | Automated testing workflow |
| `pyproject.toml` | Project metadata, dependencies, and CLI entry point |
| `uv.lock` | Locked project dependencies |
| `.python-version` | Project Python version |
| `README.md` | User-facing documentation |
| `AGENTS.md` | Instructions for AI coding agents |
| `AI_USAGE.md` | Historical record of AI assistance and development decisions |

## Coding Conventions

- Follow PEP 8 naming and formatting conventions.
- Use descriptive snake_case names for functions and variables.
- Include docstrings for public functions.
- Use type hints for function parameters and return values where practical.
- Keep functions focused on a single responsibility.
- Prefer straightforward, readable implementations over unnecessary abstractions.
- Use pathlib for filesystem operations.
- Keep analytical logic separate from command-line interaction and report presentation.
- Use pandas operations for data analysis where appropriate.
- Avoid unnecessary global variables and duplicated logic.
- Write concise, imperative commit messages that summarize the change, such as `Add CSV validation tests`.

## Data Quality Calculation Rules

Preserve the following definitions unless a change is explicitly requested:

- Dataset dimensions are based on DataFrame rows and columns.
- Total cells equal the number of rows multiplied by the number of columns.
- Missing values are identified using pandas' default missing-value handling.
- Missing-value percentages are calculated separately for each column.
- Duplicate detection considers identical full rows and excludes the first occurrence.
- Duplicate percentages are calculated using the total number of rows.
- Column data types are inferred by pandas.
- Overall completeness is the percentage of non-missing cells.
- Percentage calculations are rounded to two decimal places.
- Empty DataFrames return zero completeness when analyzed directly.

## CLI Behavior

Maintain the existing command-line interface:

- `file_path` is a required positional argument.
- `--missing` displays missing-value analysis.
- `--duplicates` displays duplicate-row analysis.
- `--types` displays column data types.
- `--completeness` displays overall completeness.
- `--output` exports the report to a text file.
- `--help` displays available arguments and options.

The complete report is displayed when no analysis flags are provided.

Multiple analysis flags may be combined. The dataset overview must always remain visible.

When an output path is provided, save the report to the specified file and display a confirmation message instead of printing the complete report.

## Error Handling

- Provide clear, readable error messages for expected input and output errors.
- Send handled error messages to standard error.
- Preserve exit code 0 for successful execution.
- Preserve exit code 1 for handled application errors.
- Preserve argparse's exit code 2 for invalid command-line arguments.
- Reject nonexistent, unsupported, empty, and header-only input files.
- Handle CSV parsing and decoding errors.
- Do not silently suppress unexpected exceptions.

## Testing Conventions

- Use pytest for automated tests.
- Follow the Arrange-Act-Assert pattern.
- Use synthetic DataFrames with known expected results.
- Use pytest's tmp_path fixture for temporary files.
- Use pytest.raises() when testing expected exceptions.
- Test normal behavior, edge cases, and error conditions.
- Keep tests independent and reproducible.
- Avoid modifying the shared sample dataset during testing.
- Do not require external network services for application tests.

## Protected Behavior and Constraints

Do not change the following without explicit approval:

- The existing `data-quality-cli` command name and entry point.
- The meaning of existing command-line arguments.
- The established data quality calculation definitions.
- The original input dataset during analysis.
- The report overwrite protection mechanism.
- The intentional missing values and duplicate records in `data/sample_data.csv`.
- The Python version or dependency management system.
- The GitHub Actions trigger for pushes to the main branch.

Do not manually edit `uv.lock`. Use uv commands when dependency changes are necessary.

Do not commit virtual environments, cache files, generated reports, credentials, or confidential datasets.

Do not rewrite Git history, force-push changes, or publish repository changes without explicit user authorization.

Do not fabricate test results or modify historical AI usage documentation to conceal mistakes.

## Continuous Integration

The GitHub Actions workflow is located at:

`.github/workflows/tests.yml`

The workflow runs automatically on pushes to the main branch and pull requests targeting the main branch.

It uses an Ubuntu runner, Python 3.12, and uv.

Preserve the locked dependency installation and automated test execution steps.

Verify that GitHub Actions passes after workflow or application changes are published.

## Workflow for Future Changes

1. Review the relevant source files, documentation, and existing tests.
2. Identify the requirements and explain any assumptions.
3. Make focused changes without modifying unrelated functionality.
4. Add or update relevant automated tests.
5. Run the complete test suite.
6. Verify affected CLI commands manually when appropriate.
7. Update README.md if user-facing behavior changes.
8. Report the changes, actual verification results, and remaining limitations.
9. Commit and push only when authorized by the user.

If a requirement is unclear or conflicts with existing behavior, ask for clarification before making significant changes.
