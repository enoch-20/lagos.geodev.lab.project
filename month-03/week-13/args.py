"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
import argparse
ap=argparse.ArgumentParser(); ap.add_argument("--lga",default="Eti Osa"); a=ap.parse_args(); print("LGA argument:",a.lga)
