"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
g.to_file(HERE/"lagos_lga.shp"); g2=gpd.read_file(HERE/"lagos_lga.shp"); print("shapefile rows",len(g2))
