"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(10,7)); g.plot(ax=ax,edgecolor="black"); ax.set_title("Lagos LGAs"); fig.savefig(HERE/"lagos_layer.png",dpi=150,bbox_inches="tight"); print("saved lagos_layer.png")
