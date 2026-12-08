"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import argparse, geopandas as gpd
ap=argparse.ArgumentParser(); ap.add_argument("--min-area",type=float,default=100); a=ap.parse_args()
g=gpd.read_file(DATA/"lagos_lga.geojson"); g["area_km2"]=g.to_crs(32631).geometry.area/1e6
print(g[g.area_km2>=a.min_area][["lga","area_km2"]].to_string(index=False))
