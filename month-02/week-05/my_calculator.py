"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
def flood_score(elev,rain_mm): return round(max(0,100-elev*4)+rain_mm/10,1)
print("Sample flood score:",flood_score(4,120))
