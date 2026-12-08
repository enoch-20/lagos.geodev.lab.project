"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import pandas as pd
df=pd.read_csv(DATA/"lagos_lga.csv")
print("Largest:",df.loc[df.area_km2.idxmax(),"lga"],df.area_km2.max(),"km2"); print("Smallest:",df.loc[df.area_km2.idxmin(),"lga"],df.area_km2.min(),"km2")
