
# User Guide

## Purpose

The Student Performance Data Quality Assurance System
checks the quality of student examination records.

## Requirements

- Python 3
- Pandas
- NumPy
- Pytest

## Instructions

1. Download the dataset from Kaggle.
2. Load the CSV file using the load_data function.
3. Run validate_data to check the records.
4. Run clean_data to clean the data.
5. Run generate_summary to calculate performance statistics.

## Validation Rules

- Student categories must match accepted values.
- Examination scores must be between 0 and 100.
- Required columns must be available.
- Missing values are reported.

## Automated Testing

Run:

python -m pytest tests -v

The test report shows whether each test passed or failed.
