"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent
import geopandas as gpd, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
rows=[]
for f in sorted((ROOT/"month-03/week-11").glob("*.geojson")):
 g=gpd.read_file(f); rows.append({"file":f.name,"features":len(g)})
 fig,ax=plt.subplots(figsize=(6,5)); g.plot(ax=ax,edgecolor="black"); ax.set_title(f.stem); fig.savefig(HERE/f"map_{f.stem}.png",dpi=100,bbox_inches="tight"); plt.close(fig)
pd.DataFrame(rows).to_csv(HERE/"my_batch_summary.csv",index=False); print(rows)
