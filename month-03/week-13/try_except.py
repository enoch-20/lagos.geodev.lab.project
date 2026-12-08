"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
for name in ["lagos_lga.csv","missing.csv"]:
 try: open(name); print(name,"opened")
 except FileNotFoundError: print(name,"not found - handled")
