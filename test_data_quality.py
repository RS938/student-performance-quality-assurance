import pandas as pd

def test_data_quality():
    data = {
        "Name": ["Ali", "Sara", "Ahmed"],
        "Age": [20, 22, 21]
    }

    df = pd.DataFrame(data)

    assert df.isnull().sum().sum() == 0
    assert len(df) == 3
    assert "Name" in df.columns
