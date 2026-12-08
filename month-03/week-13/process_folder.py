"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import pandas as pd
for p in sorted(DATA.glob("*.csv")):
 df=pd.read_csv(p); print(p.name,len(df),"rows",list(df.columns))
