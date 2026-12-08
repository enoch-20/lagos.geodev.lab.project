"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
pts=[(3.42,6.45),(3.35,6.60),(3.47,6.45)]
with rasterio.open(DEM) as s:
 for p,v in zip(pts,s.sample(pts)): print(p,"elevation m",round(float(v[0]),2))
