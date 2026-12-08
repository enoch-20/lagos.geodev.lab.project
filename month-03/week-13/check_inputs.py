"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
for name in ["lagos_lga.geojson","lagos_lga.csv","lagos_dem.tif"]:
 p=DATA/name; print(name,"exists" if p.exists() else "MISSING - download per data/README.md")
