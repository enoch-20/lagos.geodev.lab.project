"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd, pandas as pd
files=sorted((ROOT/"month-03/week-10").glob("*.geojson"))
rows=[]
for f in files:
 try: rows.append({"file":f.name,"features":len(gpd.read_file(f))})
 except Exception as e: rows.append({"file":f.name,"features":str(e)})
pd.DataFrame(rows).to_csv(HERE/"batch_summary.csv",index=False); print(rows)
