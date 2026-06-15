import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT /"data"/"capstone_project_health.csv"

def load_data() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)

def validate_data() -> bool:
    df = load_data()
    expected = {"project_id", "delivery_risk", "domain", "owner_type","active_weeks", "stale_days"}
    assert expected.issubset(df.columns)

def issue_count() -> pd.Series:
    return pd.read_csv(DATA_PATH).groupby("domain")["issue_count"].agg(average = "mean").sort_values("average", ascending=False)