"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
import geopandas as gpd, pandas as pd
from rasterio.mask import mask
g=gpd.read_file(DATA/"lagos_lga.geojson"); rows=[]
with rasterio.open(DEM) as s:
 for _,row in g.iterrows():
  try:
   a,_=mask(s,[row.geometry],crop=True); v=a[0]; v=v[v> -100]
   rows.append({"lga":row.lga,"mean_elev_m":round(float(v.mean()),2),"min_elev_m":round(float(v.min()),2),"pct_below_5m":round(float((v<5).mean()*100),1)})
  except Exception as e: print(row.lga,e)
df=pd.DataFrame(rows).sort_values("mean_elev_m"); df.to_csv(HERE/"zonal_elevation.csv",index=False); print(df.to_string(index=False))
