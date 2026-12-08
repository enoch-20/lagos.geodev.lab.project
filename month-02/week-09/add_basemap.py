"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
g=gpd.read_file(DATA/"lagos_lga.geojson"); g["area_km2"]=g.to_crs(32631).geometry.area/1e6
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
fig,ax=plt.subplots(figsize=(10,7)); g.plot(ax=ax,alpha=.6,edgecolor="black")
try:
 import contextily as cx; cx.add_basemap(ax,crs=g.crs,source=cx.providers.CartoDB.Positron); print("basemap added")
except Exception as e:
 print("Basemap unavailable (network/tiles):",e)
ax.set_title("Lagos LGAs with basemap"); fig.savefig(HERE/"basemap.png",dpi=150,bbox_inches="tight"); print("saved basemap.png")
