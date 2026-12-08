"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
import pandas as pd
df=pd.read_csv(HERE/"zonal_elevation.csv"); df["susceptibility"]=pd.cut(df.pct_below_5m,[-1,20,50,100],labels=["lower","moderate","high"])
df.to_csv(HERE/"my_zonal_susceptibility.csv",index=False); print(df.to_string(index=False))
