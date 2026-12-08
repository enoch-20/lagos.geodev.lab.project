"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
j=gpd.sjoin(pts,g[["lga","geometry"]],how="left",predicate="within"); print(j[["lga_left","lga_right"]].head().to_string(index=False)); j.drop(columns="geometry").to_csv(HERE/"centroid_join.csv",index=False)
