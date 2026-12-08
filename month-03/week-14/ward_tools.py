"""GeoDev Lab Cohort 1 - Lagos flood susceptibility. Run from repository root."""

"""Reusable helpers for Lagos LGA flood susceptibility."""
import geopandas as gpd, pandas as pd
from rasterio.mask import mask
def load_lgas(path):
    g=gpd.read_file(path); g["area_km2"]=(g.to_crs(32631).geometry.area/1e6).round(2); return g
def zonal_elevation(g, dem_path):
    import rasterio; rows=[]
    with rasterio.open(dem_path) as s:
        for _,row in g.iterrows():
            a,_=mask(s,[row.geometry],crop=True); v=a[0]; v=v[v>-100]
            rows.append({"lga":row.lga,"area_km2":row.area_km2,"mean_elev_m":round(float(v.mean()),2),
                         "pct_below_5m":round(float((v<5).mean()*100),1)})
    return pd.DataFrame(rows)
def classify(df):
    df=df.copy(); df["susceptibility"]=pd.cut(df.pct_below_5m,[-1,20,50,100],labels=["lower","moderate","high"]); return df
