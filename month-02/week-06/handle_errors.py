"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
try:
 open("missing_file.csv")
except FileNotFoundError as e:
 print("Handled error:",e)
