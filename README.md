# Lagos Flood Susceptibility — GeoDev Lab Cohort 1
Enoch Yakubu. Which Lagos LGAs are most susceptible to flooding based on low elevation and land cover?
Study area: 20 Lagos LGAs. Brief: project-brief.md. Data sources: data/README.md.
Existing file lagos-2035-flood-susceptibility.md is preserved.

## Month 1
- Week 01: Project brief. Spatial question, study area and datasets with source links.
- Week 02: Loaded Lagos LGA data and printed summary.
- Week 03: Cleaned dataset, handled missing values/duplicates/column names.
- Week 04: Mapped Lagos LGAs by area.
- Month 01 Integration: brief + loading + cleaning + map in one repository.

## Month 2
- Week 05: Python basics. Guided scripts and my_calculator/my_area.
- Week 06: Files and paths. CSV/JSON reading and writing.
- Week 07: pandas exploration of Lagos LGA areas.
- Week 08: GeoPandas vector data, CRS and area measurement.
- Week 09: Mapping and visualisation, choropleth and interactive map.
- Month 02 Integration: end-to-end script, cleaned data and finished map.

## Month 3
- Week 10: Geometries. Points, buffers, centroids, bounds, distance, contains.
- Week 11: CRS and spatial operations. Joins, overlay, clip, dissolve, nearest.
- Week 12: Rasters. Computed NDVI for central Lagos and summarised elevation per LGA.
- Week 13: Automation. Batch-processed GeoJSON files and made my scripts take arguments.
- Week 14: Integration. Built pipeline.py to run my whole flood susceptibility analysis end to end.

## How to run
Install: geopandas, pandas, matplotlib, rasterio, shapely, folium (see month-03/week-14/requirements.txt).
Download rasters per data/README.md (not committed). Run scripts from repository root, e.g.
`python month-03/week-14/pipeline.py`
