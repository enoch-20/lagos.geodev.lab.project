"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import json
d={"study_area":"Lagos","lgas":20}; (HERE/"project.json").write_text(json.dumps(d,indent=2)); print(d)
