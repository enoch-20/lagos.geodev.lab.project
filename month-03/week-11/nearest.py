"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
from shapely.geometry import Point
pt=gpd.GeoDataFrame(geometry=[Point(3.42,6.45)],crs=4326); j=gpd.sjoin_nearest(pt,g[["lga","geometry"]],distance_col="dist_deg"); print(j[["lga","dist_deg"]].to_string(index=False))
