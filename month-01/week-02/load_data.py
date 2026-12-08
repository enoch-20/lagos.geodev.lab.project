"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent

import pandas as pd
df=pd.read_csv(DATA/"lagos_lga.csv")
print(f"Rows/features: {len(df)}")
print("Columns:",list(df.columns))
print(df.head().to_string(index=False))
