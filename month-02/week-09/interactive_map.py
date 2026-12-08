"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
g=gpd.read_file(DATA/"lagos_lga.geojson"); g["area_km2"]=g.to_crs(32631).geometry.area/1e6
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
m=g.explore(column="area_km2",tooltip=["lga","area_km2"],cmap="Blues"); m.save(HERE/"interactive_map.html"); print("saved interactive_map.html")
