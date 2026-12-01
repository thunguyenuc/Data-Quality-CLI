# AI Usage

## Project Planning

I used ChatGPT to brainstorm project ideas, evaluate their complexity, and plan the structure of my Data Quality Checker CLI.

## Environment Setup and Troubleshooting

ChatGPT initially suggested installing Python and using pip to manage dependencies because Python was not recognized in my terminal. However, I showed ChatGPT my existing VS Code environment, which revealed that Python was already installed through uv. I decided to continue using uv for consistency with my coursework.

During project initialization, the final project became part of the parent folder's uv workspace. ChatGPT initially expected the virtual environment and lock file to be created inside the final project folder. After checking the directory contents and the parent configuration, we identified that the environment was being shared.

ChatGPT recommended moving the project outside the parent folder. However, I preferred to keep my existing folder organization. We resolved the issue by excluding the final project from the parent uv workspace. I verified the solution by checking the location of the virtual environment, lock file, and Python executable.

## Sample Dataset

ChatGPT generated a synthetic CSV dataset containing intentional missing values and duplicate records for development and testing.

## Reflection

This document will be updated throughout development to record AI assistance, verification methods, limitations, and lessons learned.

## Phase 2: Core Analysis Development

I used ChatGPT to help implement and understand the core data quality analysis functions in `analyzer.py`, including CSV loading, dataset dimensions, missing-value analysis, duplicate detection, data type identification, and overall data completeness.

ChatGPT suggested separating the analytical logic into individual functions to improve readability, maintainability, and testability.

I manually verified each function using the sample dataset in the VS Code terminal. I compared the actual outputs against the expected results, including 10 rows, 5 columns, 4 missing values, 1 duplicate row, and 92% overall completeness.

I also verified that the program correctly raises exceptions for nonexistent files and unsupported file formats. All manual checks produced the expected results.

No implementation errors were encountered during these checks. However, additional edge cases and automated testing will be addressed in later development phases.

## Phase 3: Command-Line Interface Development

### How AI Was Used

I used ChatGPT to guide the development of the command-line interface, including:

- Connecting the existing command-line entry point to `main.py`.
- Implementing command-line argument parsing using Python's built-in `argparse` module.
- Integrating the core analysis functions developed in Phase 2.
- Creating a formatted and readable data quality report.
- Implementing optional flags for missing values, duplicate rows, column data types, and completeness.
- Providing verification commands and expected outputs.

### Design Decisions

The command-line logic was placed in `main.py` to separate user interaction and report presentation from the analytical logic in `analyzer.py`. The CSV file path was implemented as a required positional argument.

The application displays the full report by default but allows users to select specific analysis categories through optional flags. The dataset overview remains visible regardless of the selected flags. Python's built-in formatting and argument-parsing capabilities were used to avoid unnecessary dependencies.

### Verification and Testing

I manually executed the suggested commands in Git Bash and compared the actual outputs against the expected results.

The verification covered:

- Command-line entry point functionality.
- Required positional arguments and the help menu.
- Integration with the existing analysis functions.
- Report formatting and percentage accuracy.
- Individual and combined optional flags.
- Default full-report behavior.
- Invalid arguments, nonexistent files, and unsupported file formats.
- File paths containing spaces.

All manual verification tests produced the expected results. The sample dataset consistently reported 10 rows, 5 columns, 4 missing values, 1 duplicate row, and 92% completeness.

### AI Limitations and Remaining Improvements

No unexpected implementation errors were identified during this phase. However, nonexistent files and unsupported file formats currently produce Python tracebacks rather than user-friendly error messages.

Another limitation is that the optional flags control which results are displayed rather than which calculations are performed. The application still calculates all data quality metrics internally.

The next phase will focus on improving exception handling and implementing report export functionality. Automated testing will be implemented in a later phase.

## Phase 4: Report Export and Error Handling

### How AI Was Used

I used ChatGPT to help implement exception handling, improve CSV input validation, refactor the report formatting function, and develop the text file export feature. AI also provided guidance on integrating the `--output` argument and designing manual verification tests.

### Implementation and Design Decisions

- Added error handling to display readable error messages instead of Python tracebacks.
- Added validation for empty, header-only, and malformed CSV files.
- Refactored the report formatting function to return a string that can be displayed or exported.
- Restricted report exports to `.txt` files.
- Implemented overwrite protection to prevent accidental replacement of existing files.
- Ensured that optional analysis flags also apply to exported reports.

### Issues Encountered and Resolutions

During the initial file-saving test, a `FileExistsError` occurred because the destination file already existed. This was expected behavior and confirmed that overwrite protection was working.

An `IndentationError` also occurred while integrating the `--output` argument. ChatGPT helped identify the issue and provided a corrected `main()` function. I verified the correction using Python's `py_compile` module before repeating the CLI tests.

### Verification

I manually tested the following functionality:

- Valid, missing, empty, header-only, and malformed CSV files.
- Unsupported input and output file extensions.
- Successful creation of complete and filtered text reports.
- Prevention of overwriting existing reports.
- Nonexistent output directories.
- Missing command-line arguments.
- Consistency between exported reports and terminal output.
- Appropriate exit codes for successful and unsuccessful operations.

All planned manual verification tests passed.

### Limitations and Future Improvements

The application currently supports only text file exports and does not automatically create missing destination directories. Encoding and permission error handling have not been independently verified. Malformed CSV detection also depends on pandas' parsing behavior.

In future development, I would check Python syntax immediately after modifying larger code sections and implement automated tests earlier to identify errors more efficiently.

## Phase 5: Automated Testing with Pytest

### How AI Was Used

I used ChatGPT to help design and implement automated tests for the data quality analysis functions, CSV validation, report formatting, report export, and command-line interface. AI also explained testing techniques such as the Arrange–Act–Assert pattern, temporary file fixtures, exception testing, and subprocess execution.

### Implementation and Design Decisions

- Separated analyzer tests and CLI tests into `test_analyzer.py` and `test_cli.py`.
- Used synthetic DataFrames with known expected results to verify calculation accuracy.
- Used pytest's `tmp_path` fixture to isolate temporary input and output files.
- Used `pytest.raises()` to verify exception types and error messages.
- Used `subprocess.run()` to verify CLI output, error messages, and exit codes.
- Implemented 26 automated tests, exceeding the assignment's minimum requirement of five tests.

### Issues Encountered and Resolutions

No test failures or implementation errors were encountered during this phase. I implemented and executed tests incrementally to identify potential problems before moving on to additional functionality. No changes to the existing application logic were necessary.

### Verification

I ran pytest after each group of tests was implemented. The final test suite consisted of:

- 2 dataset information tests.
- 3 missing-value analysis tests.
- 3 duplicate-row analysis tests.
- 4 data type and completeness tests.
- 6 CSV loading and validation tests.
- 2 report formatting tests.
- 3 report-saving tests.
- 3 CLI integration tests.

All 26 tests passed. I also verified test collection and manually executed the application using the sample dataset to confirm that the original functionality remained unchanged.

### Limitations and Future Improvements

Although the tests cover the major application features, they do not guarantee complete code coverage. Encoding errors, permission errors, and additional malformed CSV scenarios could be tested in the future. The CLI integration tests invoke the Python entry function rather than the installed executable directly.

In future projects, I would develop automated tests alongside application features instead of waiting until the implementation was complete. I would also consider using a code coverage tool to identify untested execution paths.

## Phase 6: Continuous Integration with GitHub Actions

### How AI Was Used

I used ChatGPT to help configure a GitHub Actions workflow that automatically executes the project's automated tests. AI provided the YAML configuration and explained workflow triggers, runner environments, repository permissions, dependency installation, and test execution.

### Implementation and Design Decisions

- Created `.github/workflows/tests.yml` to define the automated testing workflow.
- Configured the workflow to run whenever changes are pushed to the main branch or a pull request targets the main branch.
- Selected an Ubuntu runner to verify compatibility outside my local Windows development environment.
- Used Python 3.12 to maintain consistency with the local development environment.
- Used `uv sync --locked` to ensure reproducible dependency installation.
- Restricted repository permissions to read-only access.
- Configured `uv run pytest -v` to execute all automated tests with detailed output.

### Issues Encountered and Resolutions

I initially created the workflow directory without creating the YAML file. Git did not recognize the empty directory because Git tracks files rather than directories. After receiving clarification from AI, I created the `tests.yml` file and verified that Git recognized the new directory.

### Verification

Before publishing the workflow, I verified the following locally:

- Python 3.12 was configured correctly.
- Locked dependency installation completed successfully.
- All 26 automated tests passed.
- Pytest returned an exit code of zero.
- The required dependency, configuration, and test files were tracked by Git.

After committing and pushing the workflow to GitHub, I inspected the GitHub Actions execution logs. The workflow successfully installed the project dependencies and executed all 26 automated tests on a Linux runner using Python 3.12.16.

All 26 tests passed in 1.81 seconds, and the entire job completed successfully in 9 seconds. This verified that the automated testing pipeline works in both my local Windows development environment and GitHub's Linux environment.

After updating both GitHub Actions to versions that support Node.js 24, I committed and pushed the revised workflow. I verified that all 26 automated tests continued to pass, the deprecation warning was resolved, and the local Git working tree was clean.

### Limitations and Future Improvements

The workflow currently tests the application using a single operating system and Python version. Future improvements could include testing across multiple operating systems and Python versions, measuring code coverage, and incorporating automated code quality checks.

In future projects, I would configure continuous integration earlier in development so that automated tests could identify potential regressions after each implementation phase.
Although the initial GitHub Actions workflow passed all 26 tests, GitHub displayed a Node.js 20 deprecation warning. The action versions originally recommended by AI used an outdated Node.js runtime. After reviewing the warning and consulting the official action documentation with AI assistance, I updated `actions/checkout` from v4 to v5 and `astral-sh/setup-uv` from v6 to v7 to address the runtime compatibility issue.

## Phase 7: Project Documentation

### How AI Was Used

I used ChatGPT to review the existing project documentation and draft comprehensive versions of README.md and AGENTS.md. AI helped organize the documentation according to the assignment requirements and the application's implemented functionality.

### Implementation and Design Decisions

- Updated README.md to explain the completed application rather than its originally planned features.
- Included installation instructions, command-line options, expected outputs, and three realistic usage examples.
- Documented data quality calculations, error handling, project structure, automated testing, and application limitations.
- Created AGENTS.md to provide forward-looking instructions for future AI coding agents.
- Established coding conventions, testing expectations, protected functionality, and development constraints.
- Preserved AI_USAGE.md as a retrospective record of AI assistance, mistakes, verification, and lessons learned.

### Verification

I reviewed the documentation in VS Code using the Markdown preview and inspected the changes using Git. The documentation was based on the existing application implementation and project configuration rather than introducing unsupported features.

### Limitations and Future Improvements

AI-generated documentation may become outdated when application functionality changes. Future development should include documentation updates whenever commands, dependencies, calculation rules, or expected outputs are modified.

## Final Reflection

### AI Tools Used

ChatGPT was the primary AI tool used throughout this project. I used it for project planning, environment setup, code generation, troubleshooting, automated testing, continuous integration, and documentation.

### What AI Did Well

AI helped me divide the project into manageable development phases and provided explanations of unfamiliar programming concepts. It generated implementation suggestions, test cases, terminal commands, and expected outputs, which helped me develop and verify the application incrementally.

AI was particularly useful when troubleshooting the uv workspace configuration, correcting the indentation error during CLI development, and configuring automated testing with GitHub Actions.

### Where AI Made Mistakes

AI did not initially recognize that Python was already available through uv in my existing development environment. It also initially expected the project to have an independent virtual environment without accounting for the parent uv workspace.

Additionally, the original GitHub Actions configuration used action versions that relied on a deprecated Node.js runtime. Although the workflow passed, the versions needed to be updated after reviewing the warning.

These experiences demonstrated that AI-generated recommendations are not always appropriate for the actual development environment and should be verified before being accepted.

### How I Verified AI-Generated Work

I verified AI-generated work by:

- Reviewing generated code and understanding the purpose of individual functions.
- Executing commands in Git Bash and comparing actual outputs with expected results.
- Manually calculating expected data quality metrics using the synthetic sample dataset.
- Testing valid inputs, invalid inputs, and edge cases.
- Implementing and executing 26 automated pytest tests.
- Reviewing Git status, differences, and commit history.
- Inspecting GitHub Actions execution logs and resolving workflow warnings.

I made project decisions, implemented the suggested changes, executed the verification commands, and reviewed the results throughout development.

### What I Would Do Differently

In future projects, I would provide AI with more information about my existing development environment before requesting setup instructions. I would also implement automated tests and continuous integration earlier rather than waiting until the main application was complete.

I would verify recommended dependency and GitHub Actions versions against official documentation before implementing them. Additionally, I would update project documentation alongside functionality to reduce the amount of documentation work required at the end.

### Key Takeaway

This project demonstrated that AI can accelerate software development, but it does not replace developer judgment, testing, or accountability. AI-generated suggestions should be treated as proposed solutions that require review and verification rather than automatically accepted as correct.

Through this project, I developed a better understanding of Python application development, dependency management, command-line interfaces, automated testing, continuous integration, version control, and responsible AI-assisted software development.