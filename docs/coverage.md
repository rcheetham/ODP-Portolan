# OpenDataPhilly coverage

`tools/coverage.py` writes this file. It compares every dataset record in
[opendataphilly-jkan](https://github.com/opendataphilly/opendataphilly-jkan)
with `tools/sources.json`. Run it again to update it.

Each dataset has one route, the first that applies:

| Route | Meaning | Work to add it |
|---|---|---|
| mirrored | Its page, ArcGIS service or Carto table is in `sources.json` | None |
| excluded | It has data, but a decision holds it back | See the reason in [Excluded data](#excluded-data) |
| arcgis | A resource is an ArcGIS FeatureServer or MapServer layer, or an ArcGIS Hub download of one | A spec for `new_collection.py`. A Hub item on another organisation's Hub also needs its `org_url` |
| carto | A resource is a `phl.carto.com` query | A spec for `new_collection.py` |
| file | A resource is a CSV, shapefile, GeoJSON, spreadsheet or other file | A spec with `source: file` for a GeoJSON, zipped shapefile, CSV or XLSX file. Other formats need a new extractor |
| raster | A resource is imagery, a raster or a point cloud, by its format or its name | A COG or COPC pipeline |
| none | Only web pages, PDFs, feeds or live APIs | Nothing to mirror |

A dataset that `OVERRIDE` in `tools/coverage.py` names takes the route given there.
The Source column then gives the reason. A dataset that `ALSO` names holds two kinds
of data. It is listed under both routes, but the counts below count it once, under its
own route. A dataset is counted under its first category.

| Category | Datasets | mirrored | arcgis | carto | file | raster | excluded | none |
|---|---|---|---|---|---|---|---|---|
| Arts / Culture / History | 19 | 6 | 0 | 0 | 0 | 0 | 0 | 13 |
| Boundaries | 36 | 23 | 0 | 0 | 0 | 0 | 12 | 1 |
| Budget / Finance | 13 | 10 | 0 | 0 | 3 | 0 | 0 | 0 |
| Economy | 58 | 53 | 0 | 0 | 1 | 0 | 2 | 2 |
| Education | 24 | 11 | 0 | 0 | 0 | 0 | 10 | 3 |
| Elections / Politics | 17 | 10 | 0 | 0 | 4 | 0 | 0 | 3 |
| Environment | 79 | 64 | 0 | 0 | 3 | 4 | 3 | 5 |
| Food | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 1 |
| Health / Human Services | 54 | 50 | 0 | 0 | 0 | 0 | 0 | 4 |
| Parks / Recreation | 13 | 10 | 0 | 0 | 0 | 0 | 2 | 1 |
| Planning / Zoning | 37 | 30 | 0 | 0 | 1 | 0 | 5 | 1 |
| Public Safety | 45 | 28 | 0 | 0 | 1 | 0 | 11 | 5 |
| Real Estate / Land Records | 13 | 6 | 0 | 0 | 0 | 0 | 1 | 6 |
| Transportation | 62 | 37 | 0 | 0 | 8 | 0 | 3 | 14 |
| **All** | **473** | **340** | **0** | **0** | **21** | **4** | **49** | **59** |

## Excluded data

These datasets have data, but the mirror does not hold them now. A decision excludes
each one, for the reason given. `EXCLUDED` and `EXCLUDED_PUBLISHERS` in
`tools/coverage.py` hold the list. The `none` route is different. Its datasets have no
data file or service to mirror.

| Category | Dataset | Publisher | Reason | Record updated |
|---|---|---|---|---|
| Boundaries | [Chester County Building Footprints 2015](https://opendataphilly.org/datasets/chester-cty-buildingfootprints2015/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County County Boundary](https://opendataphilly.org/datasets/chester-cty-county-boundary/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County District Court Locations](https://opendataphilly.org/datasets/chester-cty-district-court-locations/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County Magisterial Districts as of Dec. 1, 2022](https://opendataphilly.org/datasets/chester-cty-magisterial-districts-as-of-dec-1-2022/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County Municipal Boundary](https://opendataphilly.org/datasets/chester-cty-municipal-boundary/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County Municipalities](https://opendataphilly.org/datasets/chester-cty-chester-county-municipalities/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County Parcels](https://opendataphilly.org/datasets/chester-cty-parcels/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County Site Address Points](https://opendataphilly.org/datasets/chester-cty-site-address-points/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County State House Districts](https://opendataphilly.org/datasets/chester-cty-state-house-districts/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County State Senate Districts](https://opendataphilly.org/datasets/chester-cty-state-senate-districts/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County US Congressional Districts](https://opendataphilly.org/datasets/chester-cty-us-congressional-districts/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Boundaries | [Chester County Zip Codes](https://opendataphilly.org/datasets/chester-cty-zipcodes/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Environment | [Chester County FEMA 100 Year Flood Zones](https://opendataphilly.org/datasets/chester-cty-fema-100-year-flood-zones/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Parks / Recreation | [Chester County Existing Surfaced Trails](https://opendataphilly.org/datasets/chester-cty-existing-surfaced-trails/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Parks / Recreation | [Chester County Municipal Recreation](https://opendataphilly.org/datasets/chester-cty-municipal-recreation/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Planning / Zoning | [2010 Urbanized Areas Around Chester County PA](https://opendataphilly.org/datasets/chester-cty-2010urbanizedareasaroundchestercountypa/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Planning / Zoning | [Chester County Impervious Surface 2015](https://opendataphilly.org/datasets/chester-cty-impervious-surface-2015/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Planning / Zoning | [Chester County Proposed Conditional Use Plans](https://opendataphilly.org/datasets/chester-cty-proposed-conditional-use-plans/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Planning / Zoning | [Chester County Proposed Land Development Plans](https://opendataphilly.org/datasets/chester-cty-proposed-land-development-plans/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Planning / Zoning | [Chester County Proposed Subdivision Plans](https://opendataphilly.org/datasets/chester-cty-proposed-subdivision-plans/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County ALS Response Territory](https://opendataphilly.org/datasets/chester-cty-als-response-territory/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County Ambulance Stations](https://opendataphilly.org/datasets/chester-cty-ambulance-stations/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County BLS Response Territory](https://opendataphilly.org/datasets/chester-cty-bls-response-territory/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County EMS Response Territory Combined](https://opendataphilly.org/datasets/chester-cty-ems-response-territory-combined/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County Fire ESZ](https://opendataphilly.org/datasets/chester-cty-fire-esz/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County Fire Hydrants](https://opendataphilly.org/datasets/chester-cty-fire-hydrants/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County Fire Response Territory](https://opendataphilly.org/datasets/chester-cty-fire-response-territory/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County Fire Stations](https://opendataphilly.org/datasets/chester-cty-fire-stations/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County Police Emergency Service Zones](https://opendataphilly.org/datasets/chester-cty-police-emergency-service-zones/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County Police Response Territory](https://opendataphilly.org/datasets/chester-cty-police-response-territory/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Public Safety | [Chester County PSAP Boundary](https://opendataphilly.org/datasets/chester-cty-psap-boundary/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Real Estate / Land Records | [Chester County Parcel Frontage Dimensions](https://opendataphilly.org/datasets/chester-cty-parcelfrontagedimensions/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Transportation | [Chester County Bridges](https://opendataphilly.org/datasets/chester-cty-bridges/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Transportation | [Chester County Railroad Lines](https://opendataphilly.org/datasets/chester-cty-railroad-lines/) | Chester County GIS | On hold until we contact the publisher about the mirror | 2026-12-22 |
| Economy | [Business Technical Support Resources](https://opendataphilly.org/datasets/business-technical-support-resources/) | City of Philadelphia | Broken source. The Carto table fails and its data is missing | 2026-12-13 |
| Economy | [Health of the City, Philadelphia Department of Public Health](https://opendataphilly.org/datasets/health-of-the-city/) | City of Philadelphia | Waits for a validator fix, https://github.com/portolan-sdi/rashid/issues/404 | 2026-12-13 |
| Environment | [Philadelphia Historic Maps](https://opendataphilly.org/datasets/historic-maps/) | City of Philadelphia | No source files. The maps are tile services with export off, and no original scan is available for download | 2026-12-17 |
| Transportation | [Parking Violations](https://opendataphilly.org/datasets/parking-violations/) | City of Philadelphia | Broken source. The Carto table fails and its data is missing | 2026-12-17 |
| Environment | [Flood Hazard Zone Layer](https://opendataphilly.org/datasets/fema-flood-hazard-zone-layer/) | Federal Insurance and Mitigation Administration (FEMA) | Broken source. The statewide PASDA layer returns an error, and the county ZIPs hold about 17 shapefiles each | 2026-12-21 |
| Education | [Philly School Experience Survey (PSES)](https://opendataphilly.org/datasets/sdp-philly-school-experience-survey/) | School District of Philadelphia | Deferred. Each school year has several tables, one for each group that answers the survey | 2026-12-20 |
| Education | [School Catchment Retention Information](https://opendataphilly.org/datasets/sdp-school-catchment-retention/) | School District of Philadelphia | Deferred. Each school year has several tables: details, counts by school and counts by catchment | 2026-12-20 |
| Education | [School District Employees](https://opendataphilly.org/datasets/sdp-district-employees/) | School District of Philadelphia | Deferred. Each school year has several tables, such as employees and teacher attendance | 2026-12-20 |
| Education | [School District Finances](https://opendataphilly.org/datasets/sdp-district-finances/) | School District of Philadelphia | Deferred. Each school year has several tables, such as budget and expenditure | 2026-12-20 |
| Education | [School District PSSA & Keystone Performance](https://opendataphilly.org/datasets/sdp-pssa-keystone-performance/) | School District of Philadelphia | Deferred. Each school year has several tables, by school and by district | 2026-12-20 |
| Education | [School District School Progress Report Data](https://opendataphilly.org/datasets/sdp-school-progress-report-data/) | School District of Philadelphia | Deferred. The page holds two report series, SPR and SPREE, in different formats | 2026-12-20 |
| Education | [School Meals and Nutrition](https://opendataphilly.org/datasets/sdp-school-meals-and-nutrition/) | School District of Philadelphia | Deferred. The food security workbooks hold several data sheets each | 2026-12-20 |
| Education | [School Performance](https://opendataphilly.org/datasets/sdp-school-performance/) | School District of Philadelphia | Deferred. Each school year has several tables, such as graduates, suspensions and screeners | 2026-12-20 |
| Education | [School Selection Information](https://opendataphilly.org/datasets/sdp-school-selection-information/) | School District of Philadelphia | Deferred. Each school year has several tables: applications and applicant demographics | 2026-12-20 |
| Education | [Youth Risk Behavior Survey (YRBS)](https://opendataphilly.org/datasets/sdp-youth-risk-behavior-survey/) | School District of Philadelphia | Deferred. Each survey workbook holds two data sheets | 2026-12-20 |

## Route: arcgis

No dataset has this route now.

## Route: carto

No dataset has this route now.

## Route: file

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Budget / Finance | [Commodities Contracts](https://opendataphilly.org/datasets/commodities-contracts/) | City of Philadelphia | CSV | 2026-12-17 |
| Budget / Finance | [Philadelphia Budget Data](https://opendataphilly.org/datasets/acouch-philadelphia-budget-data/) | Volunteer | CSV | 2026-12-17 |
| Budget / Finance | [Professional Services Contracts](https://opendataphilly.org/datasets/professional-services-contracts/) | City of Philadelphia | CSV | 2026-12-17 |
| Economy | [COVID Cumulative Historical Snapshots](https://opendataphilly.org/datasets/covid-cumulative-historical-snapshots/) | Ambient Point | CSV | 2026-12-15 |
| Elections / Politics | [Civus: Philadelphia Public Record](https://opendataphilly.org/datasets/civus-philadelphia-public-record/) | Civus | JSON | 2026-12-16 |
| Elections / Politics | [Historic Political Wards & Divisions](https://opendataphilly.org/datasets/historic-political-wards-divisions/) | OpenDataPhilly | SHP | 2026-12-20 |
| Elections / Politics | [Open Door Index](https://opendataphilly.org/datasets/open-door-index/) | Philly Civic Data Commons | CSV | 2026-12-22 |
| Elections / Politics | [Philadelphia Code and Home Rule Charter](https://opendataphilly.org/datasets/philadelphia-code-and-home-rule-charter/) | City of Philadelphia | TXT | 2026-12-13 |
| Environment | [Digital Elevation Model (DEM)](https://opendataphilly.org/datasets/digital-elevation-model-dem/) | City of Philadelphia | GDB | 2026-12-17 |
| Environment | [LiDAR-LAS data](https://opendataphilly.org/datasets/lidar-las-data/) | City of Philadelphia | GDB | 2026-12-17 |
| Environment | [Topographic Contours](https://opendataphilly.org/datasets/topographic-contours/) | City of Philadelphia | SHP | 2026-12-17 |
| Planning / Zoning | [Historic Zoning Base Maps](https://opendataphilly.org/datasets/historic-philadelphia-zoning/) | OpenDataPhilly | SHP | 2026-12-20 |
| Public Safety | [2020 Census to Police District Crosswalk](https://opendataphilly.org/datasets/2020-census-police-district-crosswalk/) | Villanova University | CSV | 2026-12-12 |
| Transportation | [Philadelphia Crash Points](https://opendataphilly.org/datasets/philadelphia-crash-points/) | Azavea | CSV, GEOJSON | 2026-12-17 |
| Transportation | [SEPTA Alerts](https://opendataphilly.org/datasets/septa-alerts/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA Bus Detours](https://opendataphilly.org/datasets/septa-bus-detours/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA Elevator Outage History](https://opendataphilly.org/datasets/septa-elevator-outage-history/) | Philly Civic Data Commons | CSV | 2026-12-22 |
| Transportation | [SEPTA Elevator Outages](https://opendataphilly.org/datasets/septa-elevator-outages/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA Metro APIs](https://opendataphilly.org/datasets/septa-metro-apis/) | SEPTA | JSON, KML | 2026-12-15 |
| Transportation | [SEPTA Regional Rail APIs](https://opendataphilly.org/datasets/septa-regional-rail-trainview/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA TransitView](https://opendataphilly.org/datasets/septa-transitview/) | SEPTA | JSON | 2026-12-13 |

## Route: raster

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Environment | [Aerial Photography (imagery)](https://opendataphilly.org/datasets/aerial-photography/) | City of Philadelphia | aerial imagery; the Tile_Index layers are its vector index | 2026-12-17 |
| Environment | [Delaware River Basin High-Resolution Land Cover](https://opendataphilly.org/datasets/delaware-river-basin-high-resolution-land-cover/) | University of Vermont Spatial Analysis Lab | IMG, TIFF | 2026-12-17 |
| Environment | [National Land Cover Database (NLCD) PA Tree Canopy Cover](https://opendataphilly.org/datasets/pa-usgs-nlcd-tree-canopy-cover/) | US Geological Survey | ArcGIS imagery service, TIFF | 2026-12-15 |
| Environment | [Pennsylvania Statewide High-Resolution Land Cover 2013](https://opendataphilly.org/datasets/pa-high-resolution-land-cover-2013/) | University of Vermont Spatial Analysis Lab | IMG | 2026-12-15 |
| Environment | [Pennsylvania Statewide High-Resolution Tree Canopy](https://opendataphilly.org/datasets/pa-high-resolution-tree-canopy/) | University of Vermont Spatial Analysis Lab | IMG | 2026-12-17 |

## Route: none

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Arts / Culture / History | [Flickr (Phila. only)](https://opendataphilly.org/datasets/flickr-phila-only/) | Flickr | API, HTML, RSS | 2026-12-17 |
| Arts / Culture / History | [Greater Philadelphia GeoHistory Network](https://opendataphilly.org/datasets/greater-philadelphia-geohistory-network/) | Athenæum of Philadelphia | HTML, RSS | 2026-12-13 |
| Arts / Culture / History | [Inventory of African American Historic Sites](https://opendataphilly.org/datasets/inventory-of-african-american-historic-sites/) | Preservation Alliance for Greater Philadelphia | PDF | 2026-12-13 |
| Arts / Culture / History | [Inventory of Historic Religious Properties](https://opendataphilly.org/datasets/inventory-of-historic-religious-properties/) | Preservation Alliance for Greater Philadelphia | PDF | 2026-12-13 |
| Arts / Culture / History | [Mid-Century Modern Architecture Inventory](https://opendataphilly.org/datasets/mid-century-modern-architecture-inventory/) | Preservation Alliance for Greater Philadelphia | PDF | 2026-12-13 |
| Arts / Culture / History | [Now & Then: Modern and Historical Images of Philadelphia](https://opendataphilly.org/datasets/now-then-modern-and-historical-images-of-philadelphia/) | Skookul.com | HTML | 2026-12-13 |
| Arts / Culture / History | [OpenMaps](https://opendataphilly.org/datasets/openmaps/) | City of Philadelphia | HTML | 2026-12-13 |
| Arts / Culture / History | [Philadelphia Architects and Buildings Project](https://opendataphilly.org/datasets/philadelphia-architects-and-buildings-project/) | Athenæum of Philadelphia | HTML | 2026-12-13 |
| Arts / Culture / History | [Philadelphia City Events](https://opendataphilly.org/datasets/philadelphia-city-events/) | City of Philadelphia | HTML | 2026-12-07 |
| Arts / Culture / History | [Philadelphia Public Art @philart.net](https://opendataphilly.org/datasets/philadelphia-public-art-philartnet/) | Philart.net | API, HTML | 2026-12-13 |
| Arts / Culture / History | [PhilaPlace](https://opendataphilly.org/datasets/hsp-philaplace/) | Historical Society of Pennsylvania | HTML | 2026-12-13 |
| Arts / Culture / History | [PhillyHistory.org](https://opendataphilly.org/datasets/phillyhistoryorg/) | City of Philadelphia | HTML, RSS | 2026-12-13 |
| Arts / Culture / History | [PHLmaps](https://opendataphilly.org/datasets/phlmaps/) | City of Philadelphia | HTML | 2026-12-13 |
| Boundaries | [Philadelphia Basemaps](https://opendataphilly.org/datasets/philadelphia-basemaps/) | City of Philadelphia | map tile caches only; no data to mirror | 2026-12-17 |
| Economy | [Census ACS 5-Year Estimates - Philadelphia](https://opendataphilly.org/datasets/census-acs-philadelphia/) | U.S. Census Bureau | API, HTML, PDF | 2026-12-17 |
| Economy | [Philadelphia Business Dashboard](https://opendataphilly.org/datasets/philadelphia-business-dashboard/) | Pew Philadelphia Research and Policy Initiative | HTML, PDF | 2026-12-13 |
| Education | [Free Library of Philadelphia RSS Feeds](https://opendataphilly.org/datasets/free-library-of-philadelphia-rss-feeds/) | Free Library of Philadelphia | RSS | 2026-12-13 |
| Education | [GreatSchools (Phila. only)](https://opendataphilly.org/datasets/greatschools-phila-only/) | GreatSchools.org | API, HTML | 2026-12-13 |
| Education | [School District School Finder](https://opendataphilly.org/datasets/sdp-school-finder/) | School District of Philadelphia | HTML | 2026-12-20 |
| Elections / Politics | [Candidates for Elected Office](https://opendataphilly.org/datasets/candidates-for-elected-office/) | City of Philadelphia | HTML | 2026-12-13 |
| Elections / Politics | [Elected Committee People](https://opendataphilly.org/datasets/elected-committee-people/) | City of Philadelphia | HTML | 2026-12-13 |
| Elections / Politics | [Philadelphia Lobbying Information System (App)](https://opendataphilly.org/datasets/philadelphia-lobbying-information-system-app/) | City of Philadelphia | HTML | 2026-12-13 |
| Environment | [Indego Bike Share Stations](https://opendataphilly.org/datasets/indego-bike-share-stations/) | City of Philadelphia | HTML | 2026-12-13 |
| Environment | [Indego Bike Share Trips](https://opendataphilly.org/datasets/indego-bike-share-trips/) | City of Philadelphia | HTML | 2026-12-13 |
| Environment | [NOWData - NOAA Online Weather Data](https://opendataphilly.org/datasets/nowdata-noaa-online-weather-data/) | NOAA | HTML | 2026-12-13 |
| Environment | [Walk Score (Phila. only)](https://opendataphilly.org/datasets/walk-score-phila-only/) | Walk Score | API, HTML | 2026-12-13 |
| Environment | [Water Service Lines](https://opendataphilly.org/datasets/pwd-water-service-lines-app/) | City of Philadelphia | HTML | 2026-04-03 |
| Food | [FooBooz Reviews](https://opendataphilly.org/datasets/foobooz-reviews/) | Foobooz | RSS | 2026-12-13 |
| Health / Human Services | [Breathe Philly](https://opendataphilly.org/datasets/dph-breathe-philly/) | City of Philadelphia | HTML | 2026-12-13 |
| Health / Human Services | [Child Care Search](https://opendataphilly.org/datasets/pa-child-care-search/) | PA Department of Human Services | HTML | 2026-12-12 |
| Health / Human Services | [Childcare Map](https://opendataphilly.org/datasets/reinvestment-fund-childcare-map/) | Reinvestment Fund | HTML | 2026-12-13 |
| Health / Human Services | [PHA Housing Sites](https://opendataphilly.org/datasets/pha-housing-sites/) | Philadelphia Housing Authority | HTML | 2026-12-13 |
| Parks / Recreation | [DVRPC's Equity Through Access Map Toolkit](https://opendataphilly.org/datasets/dvrpc-equity-through-access-map-toolkit/) | Delaware Valley Regional Planning Commission (DVRPC) | HTML | 2026-12-13 |
| Planning / Zoning | [Build Philly Now](https://opendataphilly.org/datasets/build-philly-now/) | Build Philly Now | HTML | 2026-12-21 |
| Public Safety | [District Attorney Data Dashboard](https://opendataphilly.org/datasets/district-attorney-dashboard/) | City of Philadelphia | HTML | 2026-12-13 |
| Public Safety | [District Attorney Data Download](https://opendataphilly.org/datasets/district-attorney/) | City of Philadelphia | HTML | 2026-12-17 |
| Public Safety | [Parking Jawn](https://opendataphilly.org/datasets/nhand-parking-jawn/) | Volunteer | HTML | 2026-08-07 |
| Public Safety | [Philadelphia Gun Violence Dashboard](https://opendataphilly.org/datasets/nhand-philadelphia-gun-violence-dashboard/) | Volunteer | HTML | 2026-08-07 |
| Public Safety | [Philadelphia Public Safety Guide](https://opendataphilly.org/datasets/ppdonline-public-safety-guide/) | Volunteer | HTML | 2026-12-17 |
| Real Estate / Land Records | [City Owned Properties](https://opendataphilly.org/datasets/city-owned-properties/) | City of Philadelphia | HTML | 2026-12-13 |
| Real Estate / Land Records | [Licenses and Inspections Property History](https://opendataphilly.org/datasets/licenses-and-inspections-property-history/) | City of Philadelphia | HTML | 2026-12-13 |
| Real Estate / Land Records | [Philadelphia Fair Measure](https://opendataphilly.org/datasets/nhand-property-fair-measure/) | Volunteer | HTML | 2026-08-07 |
| Real Estate / Land Records | [PhilaDox - Property Documents](https://opendataphilly.org/datasets/philadox-property-documents/) | City of Philadelphia | HTML | 2026-12-13 |
| Real Estate / Land Records | [ProgressPHL Social Progress Index Explorer](https://opendataphilly.org/datasets/controller-progress-phl/) | City of Philadelphia | HTML | 2026-12-13 |
| Real Estate / Land Records | [Zillow (Phila. only)](https://opendataphilly.org/datasets/zillow-phila-only/) | Zillow | HTML | 2026-12-13 |
| Transportation | [Circuit Map](https://opendataphilly.org/datasets/circuit-map/) | Delaware Valley Regional Planning Commission (DVRPC) | HTML | 2026-12-13 |
| Transportation | [DVRPC Traffic Count Viewer](https://opendataphilly.org/datasets/dvrpc-traffic-count-viewer/) | Delaware Valley Regional Planning Commission (DVRPC) | HTML | 2026-12-13 |
| Transportation | [Parking Locator](https://opendataphilly.org/datasets/parking-locator/) | Philadelphia Parking Authority | HTML | 2026-12-13 |
| Transportation | [Philly Freight Finder](https://opendataphilly.org/datasets/dvrpc-philly-freight-finder/) | Delaware Valley Regional Planning Commission (DVRPC) | HTML | 2026-12-13 |
| Transportation | [SEPTA GTFS Real-time Alerts and Updates](https://opendataphilly.org/datasets/septa-gtfs-alerts-updates/) | SEPTA | GTFS-RT | 2026-12-13 |
| Transportation | [SEPTA Performance Dashboards](https://opendataphilly.org/datasets/septa-dashboards/) | SEPTA | HTML | 2026-12-13 |
| Transportation | [SEPTA Real-time Map](https://opendataphilly.org/datasets/septa-real-time-map/) | SEPTA | HTML | 2026-12-13 |
| Transportation | [SEPTA Regional Rail On-time Performance Reports](https://opendataphilly.org/datasets/phor-septa-train-otp/) | Apps on Phor | HTML | 2026-12-13 |
| Transportation | [SEPTA Schedules](https://opendataphilly.org/datasets/septa-schedules/) | SEPTA | API | 2026-12-13 |
| Transportation | [SEPTA SMS Transit](https://opendataphilly.org/datasets/septa-sms-transit/) | SEPTA | API, HTML | 2026-12-13 |
| Transportation | [SEPTA Trip Planner](https://opendataphilly.org/datasets/septa-trip-planner/) | SEPTA | HTML | 2026-12-13 |
| Transportation | [Skookul SEPTA Real Time Locator](https://opendataphilly.org/datasets/skookul-septa-real-time-locator/) | Skookul.com | HTML | 2026-12-13 |
| Transportation | [Street Lane Closures - PGW](https://opendataphilly.org/datasets/street-lane-closures-pgw/) | Philadelphia Gas Works | API | 2026-12-13 |
| Transportation | [StreetSmartPHL](https://opendataphilly.org/datasets/street-smart-phl/) | City of Philadelphia | HTML | 2026-12-17 |
