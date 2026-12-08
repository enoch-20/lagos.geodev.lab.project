"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
for d in ["outputs","outputs/maps"]: (HERE/d).mkdir(parents=True,exist_ok=True); print("created",d)
