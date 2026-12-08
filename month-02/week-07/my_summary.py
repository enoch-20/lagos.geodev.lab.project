"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import pandas as pd
df=pd.read_csv(DATA/"lagos_lga.csv")
s=df.area_km2.describe(); s.to_csv(HERE/"area_summary.csv"); print(s.to_string())
