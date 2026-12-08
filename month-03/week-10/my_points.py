"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
from shapely.geometry import Point, Polygon
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
sample=pts[pts.lga.isin(["Eti Osa","Ikorodu","Alimosho","Badagry","Lagos Island"])].copy(); sample["note"]="sample flood-watch location near LGA centroid (illustrative)"; sample.to_file(HERE/"my_flood_watch_points.geojson",driver="GeoJSON"); print(sample[["lga","note"]].to_string(index=False))
