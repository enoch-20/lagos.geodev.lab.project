"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"data"
HERE=Path(__file__).resolve().parent

import pandas as pd
df=pd.read_csv(HERE/"summary.csv")
lines=["# Lagos Flood Susceptibility Report","",
f"LGAs analysed: {len(df)}. Mean elevation ranges {df.mean_elev_m.min()}–{df.mean_elev_m.max()} m.","",
"## Highest share of land below 5 m",""]
for _,r in df.sort_values("pct_below_5m",ascending=False).head(5).iterrows():
    lines.append(f"- {r.lga}: {r.pct_below_5m}% below 5 m, mean elevation {r.mean_elev_m} m ({r.susceptibility} susceptibility)")
lines+=["","## Reading","Low elevation alone does not prove flooding will occur; drainage, rainfall, land cover and defences matter. Use this as a screening layer for field verification.","",
"![Map](susceptibility_map.png)","","![Chart](pct_below_5m_chart.png)"]
(HERE/"report.md").write_text("\n".join(lines)+"\n"); print("wrote report.md")
