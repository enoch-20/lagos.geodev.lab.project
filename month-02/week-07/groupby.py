"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import pandas as pd
df=pd.read_csv(DATA/"lagos_lga.csv")
print(df.groupby("state")["area_km2"].agg(["count","sum","mean"]).to_string())
