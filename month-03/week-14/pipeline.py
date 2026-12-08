"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent

"""End-to-end Lagos flood susceptibility pipeline. Settings below; point at another area by changing AREA/DATA paths."""
import sys, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0,str(HERE))
from ward_tools import load_lgas, zonal_elevation, classify
AREA="Lagos"; LGA_FILE=DATA/"lagos_lga.geojson"; DEM_FILE=DATA/"lagos_dem.tif"; OUT=HERE
def main():
    g=load_lgas(LGA_FILE); df=classify(zonal_elevation(g,DEM_FILE))
    df=df.sort_values("pct_below_5m",ascending=False); df.to_csv(OUT/"summary.csv",index=False)
    m=g.merge(df,on=["lga","area_km2"],how="left")
    fig,ax=plt.subplots(figsize=(11,7)); m.plot(column="pct_below_5m",ax=ax,legend=True,cmap="Blues",edgecolor="black",linewidth=.4)
    ax.set_title(f"{AREA}: % of LGA land below 5 m elevation"); ax.set_axis_off(); fig.savefig(OUT/"susceptibility_map.png",dpi=150,bbox_inches="tight")
    fig,ax=plt.subplots(figsize=(11,6)); df.plot.bar(x="lga",y="pct_below_5m",ax=ax,legend=False); ax.set_ylabel("% below 5 m"); ax.set_title("Low-lying share by LGA"); plt.xticks(rotation=60,ha="right"); fig.savefig(OUT/"pct_below_5m_chart.png",dpi=150,bbox_inches="tight")
    print(df.to_string(index=False)); print("Pipeline complete: summary.csv, susceptibility_map.png, pct_below_5m_chart.png")
    import report  # writes report.md from summary.csv
if __name__=="__main__": main()
