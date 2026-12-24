
# Student Performance Data Quality Assurance System

## Project Overview

This project develops a Python-based data quality assurance
system using the Students Performance in Exams dataset.

The system checks student examination records, identifies
invalid information, cleans data and generates performance
summaries.

## Dataset

Source:
https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

The dataset contains student demographic information,
educational background and examination scores.

## Technologies

- Python
- Pandas
- NumPy
- Pytest
- Matplotlib
- Seaborn
- GitHub Actions

## Main Features

1. Dataset loading
2. Data validation
3. Missing-value detection
4. Duplicate detection
5. Category validation
6. Examination score validation
7. Data cleaning
8. Performance summaries
9. Automated testing

## Running the Project

Install the requirements:

pip install -r requirements.txt

Run the tests:

python -m pytest tests -v

## Project Structure

src/
    data_quality.py

tests/
    test_data_quality.py

.github/
    workflows/
        ci.yml
