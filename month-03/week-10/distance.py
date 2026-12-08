"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
from shapely.geometry import Point, Polygon
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
p=pts.to_crs(32631); a=p[p.lga=="Ikeja"].geometry.iloc[0]; b=p[p.lga=="Eti Osa"].geometry.iloc[0]; print("Ikeja to Eti Osa centroid km",round(a.distance(b)/1000,2))
