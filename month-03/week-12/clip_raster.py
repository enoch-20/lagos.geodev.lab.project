"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
from rasterio.windows import from_bounds
with rasterio.open(DEM) as s:
 win=from_bounds(3.2,6.4,3.6,6.65,s.transform); a=s.read(1,window=win); print("clipped shape",a.shape,"mean elev",round(float(a.mean()),2))
