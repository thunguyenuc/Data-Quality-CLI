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