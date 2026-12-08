"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
pts=g.copy(); pts["geometry"]=g.to_crs(32631).geometry.centroid.to_crs(4326)
sample=pts[pts.lga.isin(["Eti Osa","Ikorodu","Alimosho","Badagry"])]; j=gpd.sjoin(sample,g[["lga","geometry"]],how="left",predicate="within"); j.drop(columns="geometry").to_csv(HERE/"my_join.csv",index=False); print(j[["lga_left","lga_right"]].to_string(index=False))
