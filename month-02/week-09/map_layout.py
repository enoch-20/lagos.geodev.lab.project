"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
g=gpd.read_file(DATA/"lagos_lga.geojson"); g["area_km2"]=g.to_crs(32631).geometry.area/1e6
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
fig,axes=plt.subplots(1,2,figsize=(14,6)); g.plot(ax=axes[0],edgecolor="black"); axes[0].set_title("Boundaries"); g.plot(column="area_km2",ax=axes[1],legend=True,cmap="Purples",edgecolor="black",linewidth=.4); axes[1].set_title("Area"); fig.suptitle("Lagos LGA map layout"); fig.savefig(HERE/"map_layout.png",dpi=150,bbox_inches="tight"); print("saved map_layout.png")
