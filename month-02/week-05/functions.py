"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
def susceptibility(elev): return "high" if elev<5 else "moderate" if elev<15 else "lower"
print(susceptibility(3),susceptibility(20))
