"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
def classify(elev):
 return "high" if elev<5 else "moderate" if elev<15 else "lower"
if __name__=="__main__": print(classify(4))
