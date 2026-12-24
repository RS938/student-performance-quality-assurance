
import pandas as pd

REQUIRED_COLUMNS = [
    "gender",
    "race/ethnicity",
    "parental level of education",
    "lunch",
    "test preparation course",
    "math score",
    "reading score",
    "writing score"
]

VALID_CATEGORIES = {
    "gender": ["female", "male"],
    "race/ethnicity": [
        "group A", "group B", "group C",
        "group D", "group E"
    ],
    "parental level of education": [
        "some high school",
        "high school",
        "some college",
        "associate's degree",
        "bachelor's degree",
        "master's degree"
    ],
    "lunch": ["standard", "free/reduced"],
    "test preparation course": ["none", "completed"]
}

SCORE_COLUMNS = [
    "math score",
    "reading score",
    "writing score"
]


def load_data(file_path):
    return pd.read_csv(file_path)


def validate_data(data):

    errors = []

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in data.columns
    ]

    if missing_columns:
        return [f"Missing columns: {missing_columns}"]

    if data[REQUIRED_COLUMNS].isnull().any().any():
        errors.append("Missing values detected")

    for column, valid_values in VALID_CATEGORIES.items():

        values = data[column].astype(str).str.strip().str.lower()

        if not values.isin(valid_values).all():
            errors.append(f"Invalid categories in {column}")

    for column in SCORE_COLUMNS:

        scores = pd.to_numeric(data[column], errors="coerce")

        if scores.isnull().any():
            errors.append(f"Non-numeric values in {column}")

        elif ((scores < 0) | (scores > 100)).any():
            errors.append(f"Invalid scores in {column}")

    return errors


def clean_data(data):

    cleaned = data.copy()

    for column in cleaned.select_dtypes(include="object").columns:
        cleaned[column] = cleaned[column].str.strip()

    cleaned = cleaned.drop_duplicates()

    for column in SCORE_COLUMNS:
        cleaned[column] = pd.to_numeric(
            cleaned[column],
            errors="coerce"
        )

    return cleaned


def generate_summary(data):

    return {
        "total_records": len(data),
        "average_math": data["math score"].mean(),
        "average_reading": data["reading score"].mean(),
        "average_writing": data["writing score"].mean()
    }
