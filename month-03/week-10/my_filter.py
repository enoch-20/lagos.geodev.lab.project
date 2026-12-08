"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
from shapely.geometry import Point, Polygon
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
g["area_km2"]=g.to_crs(32631).geometry.area/1e6; big=g[g.area_km2>150]; big.to_file(HERE/"large_lgas.geojson",driver="GeoJSON"); print(list(big.lga))
