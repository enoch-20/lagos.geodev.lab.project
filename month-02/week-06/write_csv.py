"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import csv
rows=list(csv.DictReader(open(DATA/"lagos_lga.csv")))
with open(HERE/"lga_names.csv","w",newline="") as f:
 wtr=csv.writer(f); wtr.writerow(["lga","area_km2"]); [wtr.writerow([r["lga"],r["area_km2"]]) for r in rows]
print("wrote lga_names.csv",len(rows))
