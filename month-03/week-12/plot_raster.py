"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
with rasterio.open(DEM) as s: a=s.read(1)
fig,ax=plt.subplots(figsize=(11,4)); im=ax.imshow(a,cmap="terrain",vmin=0,vmax=60); fig.colorbar(im,ax=ax,label="Elevation m"); ax.set_title("Copernicus DEM, Lagos"); fig.savefig(HERE/"dem_map.png",dpi=120,bbox_inches="tight"); print("saved dem_map.png")
