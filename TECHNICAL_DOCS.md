
# Technical Documentation

## System Architecture

The system consists of a data loading component,
validation component, cleaning component and summary component.

## Main Functions

### load_data(file_path)

Loads a CSV dataset into a Pandas DataFrame.

### validate_data(data)

Checks required columns, missing values, categories
and examination score ranges.

### clean_data(data)

Creates a copy of the dataset, removes exact duplicate
rows, trims text and converts score columns to numeric.

### generate_summary(data)

Returns the total number of records and average
examination scores.

## Validation Rules

- Gender must be female or male.
- Race/ethnicity must be Group A to Group E.
- Lunch must be standard or free/reduced.
- Test preparation must be none or completed.
- Examination scores must be between 0 and 100.

## Testing

Pytest is used to test normal, invalid and boundary inputs.
