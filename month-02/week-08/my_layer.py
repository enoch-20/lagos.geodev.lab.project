"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd
g=gpd.read_file(DATA/"lagos_lga.geojson")
coastal=g[g.lga.isin(["Eti Osa","Badagry","Ibeju Lekki","Apapa","Lagos Island","Amuwo Odofin","Ojo"])]
coastal.to_file(HERE/"coastal_lgas.geojson",driver="GeoJSON"); print("coastal LGAs",len(coastal),list(coastal.lga))
