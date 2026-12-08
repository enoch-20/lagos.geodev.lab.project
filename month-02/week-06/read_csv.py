"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import csv
rows=list(csv.DictReader(open(DATA/"lagos_lga.csv"))); print(len(rows),rows[0])
