"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import rasterio, numpy as np
DEM=DATA/"lagos_dem.tif"; RED=DATA/"lagos_s2_red.tif"; NIR=DATA/"lagos_s2_nir.tif"
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
with rasterio.open(DEM) as s: a=s.read(1).astype(float)
low=np.clip((10-a)/10,0,1)  # low-lying index: 1 at/below 0m, 0 at/above 10m
print("low-lying index mean",round(float(low.mean()),3))
fig,ax=plt.subplots(figsize=(11,4)); im=ax.imshow(low,cmap="Blues",vmin=0,vmax=1); fig.colorbar(im,ax=ax,label="Low-lying index"); ax.set_title("My index: low-lying areas of Lagos (from DEM)"); fig.savefig(HERE/"my_map.png",dpi=120,bbox_inches="tight"); print("saved my_map.png")
