"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
from shapely.geometry import Point
for name,xy in [("Lekki sample",(3.47,6.45)),("Ikeja sample",(3.35,6.60))]:
 pt=gpd.GeoDataFrame(geometry=[Point(*xy)],crs=4326); j=gpd.sjoin_nearest(pt,g[["lga","geometry"]]); print(name,"nearest LGA:",j.lga.iloc[0])
