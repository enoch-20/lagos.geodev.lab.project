"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
from rasterio.warp import calculate_default_transform
with rasterio.open(DEM) as s:
 t,w_,h=calculate_default_transform(s.crs,"EPSG:32631",s.width,s.height,*s.bounds); print("UTM31N size",w_,h)
