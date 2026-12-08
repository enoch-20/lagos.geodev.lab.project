"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import logging
logging.basicConfig(filename=HERE/"run.log",level=logging.INFO,format="%(asctime)s %(message)s")
logging.info("Week 13 log_run executed"); print("wrote run.log")
