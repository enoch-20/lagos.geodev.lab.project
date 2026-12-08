# Project Brief — Lagos Flood Susceptibility
**Spatial question:** Which Lagos Local Government Areas are most susceptible to flooding based on low elevation and land cover, and where should mitigation be prioritised?
**Study area:** Lagos State, Nigeria — all 20 LGAs (approx. 2.7–4.4°E, 6.35–6.75°N).
**Datasets (with source links):**
- LGA boundaries: geoBoundaries / GRID3 — https://www.geoboundaries.org
- Elevation: Copernicus DEM GLO-30 — https://copernicus-dem-30m.s3.amazonaws.com
- Imagery/NDVI: Sentinel-2 L2A via Earth Search — https://earth-search.aws.element84.com/v1
- Rainfall context: CHIRPS — https://www.chc.ucsb.edu/data/chirps
- OpenStreetMap: https://www.openstreetmap.org
**Method:** zonal elevation statistics per LGA, NDVI, buffers/spatial joins, automated pipeline producing summary.csv, maps, charts and report.md.
