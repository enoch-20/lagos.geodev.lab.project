"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
with rasterio.open(DEM) as s: a=s.read(1); print(a.shape,"min",float(np.nanmin(a)),"max",float(np.nanmax(a)),"mean",round(float(np.nanmean(a)),2))
