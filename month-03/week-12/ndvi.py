"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
with rasterio.open(RED) as r, rasterio.open(NIR) as n:
 red=r.read(1).astype(float); nir=n.read(1).astype(float)
ndvi=(nir-red)/(nir+red+1e-9); ndvi=np.clip(ndvi,-1,1)
print("NDVI mean",round(float(np.nanmean(ndvi)),3),"min",round(float(np.nanmin(ndvi)),3),"max",round(float(np.nanmax(ndvi)),3))
fig,ax=plt.subplots(figsize=(10,6)); im=ax.imshow(ndvi,cmap="RdYlGn",vmin=-.2,vmax=.8); fig.colorbar(im,ax=ax,label="NDVI"); ax.set_title("Sentinel-2 NDVI, central Lagos, 24 Jan 2025"); fig.savefig(HERE/"ndvi_map.png",dpi=120,bbox_inches="tight"); print("saved ndvi_map.png")
