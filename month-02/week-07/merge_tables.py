"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import pandas as pd
df=pd.read_csv(DATA/"lagos_lga.csv")
extra=pd.DataFrame({"lga":df.lga,"coastal":df.lga.isin(["Eti Osa","Badagry","Ibeju Lekki","Apapa","Lagos Island","Amuwo Odofin","Ojo"])})
print(df.merge(extra,on="lga").head().to_string(index=False))
