import pandas as pd


def test_sample():
    df = pd.read_csv("flights.csv")
    assert list(df.columns) == ["flight", "time", "battery_voltage", "battery_current"]
    assert df.groupby("flight").size().to_dict() == {"A": 3, "B": 3}
