from pathlib import Path
import pandas as pd
DATA_PATH = Path(__file__).resolve().parents[2] / "data" / "vehicle_failure_prediction_100000.csv"
def load_fleet():
    return pd.read_csv(DATA_PATH)
