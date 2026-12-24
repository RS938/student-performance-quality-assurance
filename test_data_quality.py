- name: Run automated tests
  run: pytest
import sys
import os
import pandas as pd

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.data_quality import (
    validate_data,
    clean_data,
    generate_summary
)


def valid_sample():

    return pd.DataFrame({
        "gender": ["female"],
        "race/ethnicity": ["group B"],
        "parental level of education": ["bachelor's degree"],
        "lunch": ["standard"],
        "test preparation course": ["completed"],
        "math score": [85],
        "reading score": [90],
        "writing score": [88]
    })


def test_valid_data_passes():

    assert validate_data(valid_sample()) == []


def test_missing_value_is_detected():

    data = valid_sample()
    data.loc[0, "math score"] = None

    assert len(validate_data(data)) > 0


def test_invalid_score_is_detected():

    data = valid_sample()
    data.loc[0, "math score"] = 105

    assert len(validate_data(data)) > 0


def test_negative_score_is_detected():

    data = valid_sample()
    data.loc[0, "reading score"] = -5

    assert len(validate_data(data)) > 0


def test_invalid_category_is_detected():

    data = valid_sample()
    data.loc[0, "gender"] = "unknown"

    assert len(validate_data(data)) > 0


def test_missing_column_is_detected():

    data = valid_sample().drop(columns=["math score"])

    assert len(validate_data(data)) > 0


def test_clean_data_removes_duplicate_rows():

    data = pd.concat(
        [valid_sample(), valid_sample()],
        ignore_index=True
    )

    cleaned = clean_data(data)

    assert len(cleaned) == 1


def test_clean_data_removes_text_spaces():

    data = valid_sample()
    data.loc[0, "gender"] = " female "

    cleaned = clean_data(data)

    assert cleaned.loc[0, "gender"] == "female"


def test_summary_record_count():

    data = valid_sample()

    summary = generate_summary(data)

    assert summary["total_records"] == 1


def test_summary_average_math():

    data = valid_sample()

    summary = generate_summary(data)

    assert summary["average_math"] == 85
