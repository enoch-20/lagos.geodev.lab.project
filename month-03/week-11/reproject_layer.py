"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
p=g.to_crs(32631); print(p.crs); p.to_file(HERE/"lagos_lga_utm31n.geojson",driver="GeoJSON"); print("saved UTM31N layer")
