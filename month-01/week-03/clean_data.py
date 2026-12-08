"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent

import pandas as pd, numpy as np
df=pd.read_csv(DATA/"lagos_lga.csv")
# Introduce labelled sample errors to demonstrate cleaning
messy=df.copy(); messy.columns=[c.upper()+" " for c in messy.columns]
messy.loc[1,"AREA_KM2 "]=np.nan
messy=pd.concat([messy,messy.iloc[[0]]],ignore_index=True)
messy.to_csv(HERE/"lagos_lga_messy_sample.csv",index=False)
clean=messy.copy(); clean.columns=[c.strip().lower() for c in clean.columns]
clean=clean.drop_duplicates(subset=["lga"]).dropna(subset=["area_km2"])
clean.to_csv(HERE/"lagos_lga_clean.csv",index=False)
print(f"Messy rows: {len(messy)} -> clean rows: {len(clean)}")
print(clean.head().to_string(index=False))
