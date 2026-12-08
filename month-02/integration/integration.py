"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent

import geopandas as gpd, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
g=gpd.read_file(DATA/"lagos_lga.geojson")
g["area_km2"]=(g.to_crs(32631).geometry.area/1e6).round(2)
g.drop(columns="geometry").to_csv(HERE/"cleaned_lga.csv",index=False)
fig,ax=plt.subplots(figsize=(11,7)); g.plot(column="area_km2",ax=ax,legend=True,cmap="Blues",edgecolor="black",linewidth=.4)
ax.set_title("Month 02 integration: Lagos LGAs by area"); ax.set_axis_off()
fig.savefig(HERE/"integration_map.png",dpi=150,bbox_inches="tight")
print(g[["lga","area_km2"]].sort_values("area_km2",ascending=False).to_string(index=False))
print("Saved cleaned_lga.csv and integration_map.png")
