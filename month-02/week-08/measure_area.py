"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
g["area_km2"]=g.to_crs(32631).geometry.area/1e6; print(g[["lga","area_km2"]].sort_values("area_km2",ascending=False).head().to_string(index=False))
