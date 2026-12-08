"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
from shapely.geometry import box
clip=gpd.clip(g,box(3.2,6.4,3.6,6.65)); print("clipped LGAs",len(clip),list(clip.lga)); clip.to_file(HERE/"clipped_lgas.geojson",driver="GeoJSON")
