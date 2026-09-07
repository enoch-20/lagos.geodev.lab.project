# Lagos State 2035 Future Flood Susceptibility Project Brief

## The question

Which areas of Lagos State are likely to have low, moderate, high, or very high flood susceptibility by 2035 under projected land-use and rainfall conditions?

## Why it matters

Lagos State is a densely populated, low-lying coastal environment exposed to intense rainfall, surface-water accumulation, drainage limitations, waterways, wetlands and coastal conditions. This project will use a 2010 AHP flood-susceptibility model as the baseline, model historical land-use change, use CA-Markov to predict 2035 Land Use/Land Cover (LULC), and then run a future flood-susceptibility weighted overlay in QGIS.

The result will support spatial planning, drainage improvement, flood preparedness, infrastructure planning and climate-adaptation decisions.

> **Scope note:** The main output is a **2035 future flood-susceptibility map**, not a hydraulic prediction of exact flood depth. Exact inundation depth/extent would require an additional hydrologic/hydraulic model such as HEC-RAS.

## The data I need

- **Lagos State administrative boundary** — GADM — https://gadm.org/download_country.html — GeoPackage/Shapefile — Small
- **Digital Elevation Model (DEM)** — Copernicus DEM GLO-30 via OpenTopography — https://portal.opentopography.org/raster?dataset_name=Copernicus — Raster/GeoTIFF — Tens to hundreds of MB depending on download
- **Historical rainfall** — CHIRPS v3 — https://www.chc.ucsb.edu/data/chirps3 — GeoTIFF/NetCDF/COG — Depends on period/product
- **CHIRPS v3 data repository** — https://data.chc.ucsb.edu/products/CHIRPS/v3.0/ — GeoTIFF/NetCDF/COG — Depends on period/product
- **Future rainfall / precipitation** — WorldClim CMIP6 — https://www.worldclim.org/data/cmip6/cmip6climate.html — GeoTIFF — Depends on GCM, SSP and resolution
- **Historical LULC source imagery** — USGS Landsat / EarthExplorer — https://earthexplorer.usgs.gov/ — GeoTIFF scenes — Typically hundreds of MB per scene/product
- **USGS Landsat data access** — https://www.usgs.gov/landsat-missions/landsat-data-access — Landsat Collection 2 — Varies
- **Surface-water occurrence** — JRC Global Surface Water — https://global-surface-water.appspot.com/ — Raster/GeoTIFF — Depends on layer
- **Waterways, rivers and drainage** — OpenStreetMap — https://www.openstreetmap.org/ — Vector — Depends on extract
- **Nigeria OSM extract** — Geofabrik — https://download.geofabrik.de/africa/nigeria.html — PBF/Shapefile — Large for national extract
- **Buildings/settlements** — OpenStreetMap — https://www.openstreetmap.org/ — Vector — Depends on extract
- **Global sea-level observations** — NASA Sea Level Indicator — https://science.nasa.gov/earth/explore/earth-indicators/sea-leve/ — Time series — Small
- **Coastal sea-level resources** — NASA Sea Level Portal — https://sealevel.nasa.gov/ — Time series/model products — Depends on product

## What each dataset will be used for

| Dataset | Use |
|---|---|
| Lagos boundary | Study boundary and clipping |
| DEM | Elevation, slope and terrain-related susceptibility |
| Historical rainfall | Historical rainfall factor |
| CMIP6 precipitation | Future rainfall scenario |
| Historical Landsat/LULC | LULC change and CA-Markov inputs |
| JRC Global Surface Water | Surface-water occurrence/recurrence |
| OSM waterways | Rivers, streams, canals and drainage |
| Buildings/settlements | Exposure analysis |
| Sea-level information | Coastal-change context/scenario |
| 2010 AHP factors/weights | Baseline and future weighted overlay |

## Method

### 1. Establish the 2010 baseline

Use the existing 2010 AHP weighted-overlay model. Keep the documented factors, reclassification rules and AHP weights.

### 2. Prepare historical LULC

Create comparable maps for at least two dates, preferably several dates such as **2010 → 2015 → 2020 → 2025**. Keep classes, CRS, resolution, extent and grid alignment consistent.

### 3. Analyse LULC change

Calculate class areas and important transitions such as vegetation/wetland/open land to built-up.

### 4. Predict 2035 LULC using CA-Markov

Use **TerrSet**:

**Historical LULC → Markov transition probabilities → CA spatial allocation → predicted 2035 LULC**

Validate the approach first by predicting a known historical year and comparing it with the observed map.

### 5. Prepare future flood factors in QGIS

Bring the predicted 2035 LULC into QGIS. Prepare the documented 2035 rainfall scenario. Static terrain factors can normally remain unchanged, while dynamic factors such as LULC and rainfall are updated.

### 6. Run the 2035 AHP overlay

Reclassify future factors using the established susceptibility scoring system and use:

**QGIS → Raster → Raster Calculator**

Conceptually:

**Future Flood Susceptibility = Σ (AHP weight × reclassified factor)**

### 7. Produce the final map

Classify the result into Very Low, Low, Moderate, High and Very High, or the project's chosen classes.

### 8. Compare 2010 and 2035

Calculate class area, percentage and spatial change. Produce a 2010–2035 change map.

### 9. Conduct exposure analysis

Overlay high/very-high susceptibility with buildings, roads, schools, hospitals, markets and other critical infrastructure.

## Expected outputs

- Lagos study-area map
- DEM/elevation map
- Slope map
- Historical rainfall map
- Future rainfall scenario map
- Historical LULC maps
- LULC change maps
- 2010 AHP flood-susceptibility map
- CA-Markov transition/validation results
- Predicted 2035 LULC map
- 2035 future flood-susceptibility map
- 2010 vs 2035 change map
- Susceptibility area/percentage tables
- Exposure map
- Final GIS layouts and charts

## Software

- **QGIS** — data preparation, raster processing, AHP weighted overlay and maps
- **TerrSet** — CA-Markov LULC prediction
- **Excel/LibreOffice Calc** — AHP matrix and statistics

**Coding requirement:** No Python programming is required for the core workflow.

## Important data-source notes

### CHIRPS v3

CHIRPS v3 provides a 40+ year rainfall record from 1981 to near-present at approximately 0.05° resolution and is available in GeoTIFF, NetCDF, BIL and COG formats.

Official:
https://www.chc.ucsb.edu/data/chirps3

Repository:
https://data.chc.ucsb.edu/products/CHIRPS/v3.0/

### WorldClim CMIP6

WorldClim provides downscaled CMIP6 future climate projections. The **2021–2040** period contains 2035 and provides SSP126, SSP245, SSP370 and SSP585 scenarios.

Official:
https://www.worldclim.org/data/cmip6/cmip6climate.html

A first scenario can be **2021–2040, SSP2-4.5**, with SSP5-8.5 added as a sensitivity scenario if required.

### Copernicus DEM GLO-30

OpenTopography provides access to Copernicus GLO-30.

https://portal.opentopography.org/raster?dataset_name=Copernicus

### Landsat

USGS provides free Landsat access through EarthExplorer and other systems.

https://earthexplorer.usgs.gov/

https://www.usgs.gov/landsat-missions/landsat-data-access

### JRC Global Surface Water

https://global-surface-water.appspot.com/

### OpenStreetMap

https://www.openstreetmap.org/

Nigeria extract:
https://download.geofabrik.de/africa/nigeria.html

### Sea level

NASA Sea Level Indicator:
https://science.nasa.gov/earth/explore/earth-indicators/sea-leve/

For explicit 2035 coastal inundation, use a suitable regional/local projection rather than converting a global sea-level number directly into a Lagos inundation map.

## Hardest dataset to download first

**Test the future climate/rainfall dataset first.**

Download a WorldClim CMIP6 precipitation product for **2021–2040** and a selected SSP/GCM.

Confirm that it:
- downloads successfully;
- covers Lagos;
- contains precipitation;
- opens correctly in QGIS;
- has a suitable resolution;
- has understood units/time period; and
- can be documented in the methodology.

If it fails these tests, change the climate-data choice before building the final model.

## Repository structure

```text
lagos-2035-flood-susceptibility/
├── README.md
├── project-brief.md
├── data/
│   └── README.md
├── qgis/
│   └── README.md
├── terrset/
│   └── README.md
├── methodology/
│   └── README.md
└── results/
    └── README.md
```

Large raw datasets should normally remain outside GitHub. Store them locally or in an appropriate data repository and document the official download links.

## README text

# Lagos State 2035 Flood Susceptibility Project

A GIS-based study of future flood susceptibility in Lagos State using AHP weighted overlay, historical LULC change and CA-Markov modelling.

The project uses QGIS for GIS processing and AHP modelling and TerrSet for CA-Markov prediction of 2035 LULC.

See [project-brief.md](project-brief.md) for the full question, datasets, official data sources and methodology.

## First GitHub milestone

1. Create a public repository.
2. Add `project-brief.md`.
3. Add `README.md`.
4. Download and test at least one dataset.
5. Make at least two commits:
   - `Initial repository and project brief`
   - `Add tested dataset/source notes`

## Suggested repository name

`lagos-2035-flood-susceptibility`

## Suggested repository description

GIS-based 2035 flood-susceptibility modelling for Lagos State using AHP, QGIS and CA-Markov LULC prediction.
