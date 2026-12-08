"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
g=gpd.read_file(DATA/"lagos_lga.geojson"); g["area_km2"]=g.to_crs(32631).geometry.area/1e6
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
fig,ax=plt.subplots(figsize=(10,7)); g.plot(column="area_km2",ax=ax,legend=True,cmap="Blues",edgecolor="black",linewidth=.4); ax.set_title("Choropleth: area km2"); fig.savefig(HERE/"choropleth.png",dpi=150,bbox_inches="tight"); print("saved choropleth.png")
