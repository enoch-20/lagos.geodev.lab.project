"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
buf=pts[pts.lga=="Eti Osa"].to_crs(32631); buf["geometry"]=buf.geometry.buffer(3000); inter=gpd.overlay(g.to_crs(32631),buf,how="intersection"); print("intersection features",len(inter)); inter.to_crs(4326).to_file(HERE/"intersection.geojson",driver="GeoJSON")
