# OpenDataPhilly coverage

`tools/coverage.py` writes this file. It compares every dataset record in
[opendataphilly-jkan](https://github.com/opendataphilly/opendataphilly-jkan)
with `tools/sources.json`. Run it again to update it.

Each dataset has one route, the first that applies:

| Route | Meaning | Work to add it |
|---|---|---|
| mirrored | Its page, ArcGIS service or Carto table is in `sources.json` | None |
| arcgis | A resource is an ArcGIS FeatureServer or MapServer layer | A spec for `new_collection.py` |
| carto | A resource is a `phl.carto.com` query | A spec for `new_collection.py` |
| file | A resource is a CSV, shapefile, GeoJSON, spreadsheet or other file | A new extractor |
| raster | A resource is imagery, a raster or a point cloud | A COG or COPC pipeline |
| none | Only web pages, PDFs, feeds or live APIs | Nothing to mirror |

A dataset is counted under its first category.

| Category | Datasets | mirrored | arcgis | carto | file | raster | none |
|---|---|---|---|---|---|---|---|
| Arts / Culture / History | 19 | 1 | 1 | 3 | 1 | 0 | 13 |
| Boundaries | 36 | 6 | 18 | 0 | 12 | 0 | 0 |
| Budget / Finance | 13 | 1 | 2 | 7 | 3 | 0 | 0 |
| Economy | 57 | 3 | 43 | 6 | 3 | 0 | 2 |
| Education | 24 | 0 | 4 | 2 | 15 | 0 | 3 |
| Elections / Politics | 16 | 3 | 1 | 2 | 7 | 0 | 3 |
| Environment | 77 | 3 | 45 | 10 | 12 | 1 | 6 |
| Food | 3 | 0 | 2 | 0 | 0 | 0 | 1 |
| Health / Human Services | 53 | 1 | 32 | 2 | 14 | 0 | 4 |
| Health and Human Services | 2 | 0 | 2 | 0 | 0 | 0 | 0 |
| Parks / Recreation | 13 | 1 | 7 | 0 | 4 | 0 | 1 |
| Planning / Zoning | 35 | 8 | 15 | 6 | 5 | 0 | 1 |
| Public Safety | 45 | 4 | 18 | 3 | 15 | 0 | 5 |
| Real Estate / Land Records | 13 | 2 | 2 | 1 | 2 | 0 | 6 |
| Transportation | 61 | 2 | 18 | 4 | 23 | 0 | 14 |
| **All** | **467** | **35** | **210** | **46** | **116** | **1** | **59** |

## Route: arcgis

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Arts / Culture / History | [Neighborhood Advisory Committees (NACs)](https://opendataphilly.org/datasets/neighborhood-advisory-committees-nacs/) | City of Philadelphia | NAC_Offices | 2026-12-13 |
| Boundaries | [Center City District Police Boundary](https://opendataphilly.org/datasets/center-city-district-police-boundary/) | City of Philadelphia | CCD_BOUNDARY, CCD_POLICE | 2026-12-13 |
| Boundaries | [City Plan Boundary](https://opendataphilly.org/datasets/city-plan-boundary/) | City of Philadelphia | City_Plan_Boundary | 2026-12-13 |
| Boundaries | [Green Stormwater Infrastructure (GSI) Planning Parcels](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-gsi-planning-parcels/) | City of Philadelphia | GSI_Planning_Parcels | 2026-12-13 |
| Boundaries | [Leaf Collection Areas](https://opendataphilly.org/datasets/leaf-collection-areas/) | City of Philadelphia | Leaf_Collection_Areas, Leaf_Collection_Areas_Arc | 2026-12-13 |
| Boundaries | [Licenses and Inspections Districts](https://opendataphilly.org/datasets/licenses-and-inspections-districts/) | City of Philadelphia | DISTRICTS_BROAD, LI_DISTRICTS | 2026-12-13 |
| Boundaries | [Parks & Recreation Districts](https://opendataphilly.org/datasets/parks-recreation-districts/) | City of Philadelphia | PPR_Districts_2011, PPR_Districts_2018 | 2026-12-13 |
| Boundaries | [Parks and Recreation (PPR) Operations District Boundaries](https://opendataphilly.org/datasets/ppr-ops-districts/) | City of Philadelphia | ppr_ops_districts | 2026-12-13 |
| Boundaries | [Parks and Recreation Park Tree District Boundaries](https://opendataphilly.org/datasets/ppr-tree-districts/) | City of Philadelphia | ppr_parktree_districts | 2026-11-23 |
| Boundaries | [Philadelphia Basemaps](https://opendataphilly.org/datasets/hex-grids/) | City of Philadelphia | h3_hex_grid_r10, h3_hex_grid_r7, h3_hex_grid_r8, h3_hex_grid_r9 |  |
| Boundaries | [Philadelphia Basemaps](https://opendataphilly.org/datasets/philadelphia-basemaps/) | City of Philadelphia | CityBasemap, CityBasemap_Labels, CityBasemap_Labels_World, CityBasemap_Slate, CityBasemap_World, DORBasemap, DORBasemap_Labels | 2026-12-13 |
| Boundaries | [Philly Rising Boundaries](https://opendataphilly.org/datasets/philly-rising-boundaries/) | City of Philadelphia | PhillyRising_Boundaries |  |
| Boundaries | [Police Service Areas](https://opendataphilly.org/datasets/police-service-areas/) | City of Philadelphia | Boundaries_PSA | 2026-12-13 |
| Boundaries | [PPR Program Districts](https://opendataphilly.org/datasets/ppr-program-districts/) | City of Philadelphia | PPR_Prog_Districts_2023, ppr_prog_districts | 2026-12-13 |
| Boundaries | [PPR Street Tree District Boundaries](https://opendataphilly.org/datasets/ppr-street-tree-districts/) | City of Philadelphia | ppr_streettree_districts | 2026-11-23 |
| Boundaries | [Sanitation Districts](https://opendataphilly.org/datasets/sanitation-districts/) | City of Philadelphia | Sanitation_Districts, Sanitation_Districts_arc | 2026-12-13 |
| Boundaries | [Special Vending Districts](https://opendataphilly.org/datasets/special-vending-districts/) | City of Philadelphia | Vending_Special_Districts | 2026-12-13 |
| Boundaries | [Vending Regulations](https://opendataphilly.org/datasets/vending-regulations/) | City of Philadelphia | vending_regulations | 2026-12-13 |
| Boundaries | [Zip Codes](https://opendataphilly.org/datasets/zip-codes/) | City of Philadelphia | Zipcodes_Arc, Zipcodes_Poly | 2026-12-13 |
| Budget / Finance | [City Facilities (Master Facilities Database)](https://opendataphilly.org/datasets/city-facilities-master-facilities-database/) | City of Philadelphia | City_Facilities_pub | 2026-12-13 |
| Budget / Finance | [Housing Counseling Agencies](https://opendataphilly.org/datasets/housing-counseling-agencies/) | City of Philadelphia | HousingCounselingAgencies | 2026-12-13 |
| Economy | [Affordable Housing Production](https://opendataphilly.org/datasets/affordable-housing-production/) | City of Philadelphia | AffordableHousingProduction | 2026-12-13 |
| Economy | [AMS Latest Air Quality Sensor Readings](https://opendataphilly.org/datasets/ams-latest-air-quality-sensor-readings/) | City of Philadelphia | LATEST_CORE_SITE_READINGS | 2026-12-13 |
| Economy | [ARCHIVED: Philadelphia Food Access](https://opendataphilly.org/datasets/archived-philadelphia-food-access/) | City of Philadelphia | LNA_HP_Food_Access, Walkable_Access_Healthy_Food | 2026-12-13 |
| Economy | [Boost Your Business Program](https://opendataphilly.org/datasets/boost_business/) | City of Philadelphia | boost_your_business | 2026-12-13 |
| Economy | [Business Improvement Districts (BID)](https://opendataphilly.org/datasets/business-improvement-districts/) | City of Philadelphia | business_improvement_districts | 2026-12-13 |
| Economy | [Catalyst Fund Grants](https://opendataphilly.org/datasets/catalyst-fund-grants/) | City of Philadelphia | catalyst_fund | 2026-12-13 |
| Economy | [Center City District Boundary (Business Improvement District)](https://opendataphilly.org/datasets/center-city-district-boundary-business-improvement-district/) | City of Philadelphia | CCD_BOUNDARY | 2026-12-13 |
| Economy | [Certified for Rental Suitability](https://opendataphilly.org/datasets/certified-for-rental-suitability/) | City of Philadelphia | CERT_RENTAL_SUTBLTY | 2026-12-13 |
| Economy | [Commerce Grants by Hex Bin](https://opendataphilly.org/datasets/commerce-grants-by-hex-bin/) | City of Philadelphia | hex_commerce_grants | 2026-12-13 |
| Economy | [Commercial Corridors of Philadelphia](https://opendataphilly.org/datasets/commercial-corridors-of-philadelphia/) | City of Philadelphia | Commercial_Corridors | 2026-12-13 |
| Economy | [COVID-19 Test Sites](https://opendataphilly.org/datasets/covid-19-test-sites/) | City of Philadelphia | PHL_COVID19_Testing_Sites_PUBLICVIEW | 2026-12-13 |
| Economy | [CREAL Loan Program](https://opendataphilly.org/datasets/creal-program/) | City of Philadelphia | commercial_real_estate_acquisition_loan_program | 2026-12-13 |
| Economy | [Empowerment Zones](https://opendataphilly.org/datasets/empowerment-zones/) | City of Philadelphia | Empowerment_Zones | 2026-12-13 |
| Economy | [Health of the City, Philadelphia Department of Public Health](https://opendataphilly.org/datasets/health-of-the-city/) | City of Philadelphia | health_of_the_city | 2026-12-13 |
| Economy | [Instore Forgivable Loan Program](https://opendataphilly.org/datasets/instore-forgivable-loan-program/) | City of Philadelphia | instore_program | 2026-12-13 |
| Economy | [L&I Enforcement Actions](https://opendataphilly.org/datasets/licenses-and-inspections-enforcement-actions/) | City of Philadelphia | enforcement_actions | R/P1D |
| Economy | [Language Services Usage](https://opendataphilly.org/datasets/language-services-usage/) | City of Philadelphia | Lang_Access_Services | 2026-12-13 |
| Economy | [Licenses and Inspections Building Certifications](https://opendataphilly.org/datasets/licenses-and-inspections-building-certifications/) | City of Philadelphia | BUILDING_CERTS, BUILDING_CERT_SUMMARY | 2026-12-13 |
| Economy | [Licenses and Inspections Dumpsters](https://opendataphilly.org/datasets/licenses-and-inspections-dumpsters/) | City of Philadelphia | dumpsters | 2026-10-03 |
| Economy | [Licenses and Inspections Ease of Business](https://opendataphilly.org/datasets/licenses-and-inspections-ease-of-business/) | City of Philadelphia | ease_of_business | 2026-12-13 |
| Economy | [Licenses and Inspections Permit Documents](https://opendataphilly.org/datasets/licenses-and-inspections-permit-documents/) | City of Philadelphia | permit_documents | 2026-12-12 |
| Economy | [Licenses and Inspections: BEE Case Inspections](https://opendataphilly.org/datasets/licenses-and-inspections-bee-investigations/) | City of Philadelphia | bee_case_investigations | 2026-12-12 |
| Economy | [Metrics for Philly Stat 360](https://opendataphilly.org/datasets/phillystat360-metrics/) | City of Philadelphia | metrics | 2026-12-13 |
| Economy | [Neighborhood Food Retail](https://opendataphilly.org/datasets/neighborhood-food-retail/) | City of Philadelphia | NeighborhoodFoodRetail | 2026-12-13 |
| Economy | [Neighborhood Funding Stream Program](https://opendataphilly.org/datasets/neighborhood-dunding-atream-program/) | City of Philadelphia | neighborhood_funding_stream_program | 2026-12-13 |
| Economy | [Non-Thru Streets for Trucks](https://opendataphilly.org/datasets/non-thru-streets-for-trucks/) | City of Philadelphia | No_thru_Trucks | 2026-12-13 |
| Economy | [Philadelphia Business Lending Network Incentive Grant Program](https://opendataphilly.org/datasets/pbln-program-grants/) | City of Philadelphia | philadelphia_business_lending_network_incentive_grant_program | 2026-12-13 |
| Economy | [Philadelphia Household Internet Assessment Survey](https://opendataphilly.org/datasets/philadelphia-household-internet-assessment-survey/) | City of Philadelphia | PHL_Household_Internet_2021 | 2026-12-13 |
| Economy | [PHL Made Grant Program](https://opendataphilly.org/datasets/phl-made-grant-program/) | City of Philadelphia | phl_made_grant_program | 2026-12-13 |
| Economy | [Piers](https://opendataphilly.org/datasets/piers/) | City of Philadelphia | piers | 2026-12-13 |
| Economy | [Quality Jobs Program](https://opendataphilly.org/datasets/quality-jobs-program/) | City of Philadelphia | quality_jobs_program | 2026-12-13 |
| Economy | [Redevelopment Certified Areas](https://opendataphilly.org/datasets/redevelopment-certified-areas/) | City of Philadelphia | Redevelopment_Certified_Areas | 2026-12-13 |
| Economy | [Storefront Improvement Program Grants Disbursed](https://opendataphilly.org/datasets/storefront-improvement-program-grants-disbursed/) | City of Philadelphia | Storefront_Improvement, hex_storefront_improvement | 2026-12-13 |
| Economy | [Street Nodes](https://opendataphilly.org/datasets/street-nodes/) | City of Philadelphia | Street_Nodes | 2026-12-13 |
| Economy | [Street Place Names](https://opendataphilly.org/datasets/street-place-names/) | City of Philadelphia | place_names | 2026-12-13 |
| Economy | [Street Poles](https://opendataphilly.org/datasets/street-poles/) | City of Philadelphia | Street_Poles | 2026-12-13 |
| Economy | [Taking Care of Business (TCB) Clean Corridors Program](https://opendataphilly.org/datasets/taking-care-of-business/) | City of Philadelphia | taking_care_of_business | 2026-12-13 |
| Economy | [Taking Care of Business Trees Planted](https://opendataphilly.org/datasets/tcb-trees-planted/) | City of Philadelphia | tcb_trees | 2026-08-28 |
| Economy | [TMF Emergency Grant Program](https://opendataphilly.org/datasets/tmf-emergency-grants/) | City of Philadelphia | tmf_emergency_grant_program | 2026-12-13 |
| Economy | [Tobacco Retailer Permits](https://opendataphilly.org/datasets/tobacco-retailer-permits/) | City of Philadelphia | Tobacco_Retailer_Permits | 2026-12-15 |
| Economy | [Vending Prohibited Streets](https://opendataphilly.org/datasets/vending-prohibited-streets/) | City of Philadelphia | Vending_Prohibited_Streets | 2026-12-13 |
| Economy | [Vending Prohibition Exceptions](https://opendataphilly.org/datasets/vending-prohibition-exceptions/) | City of Philadelphia | Vending_Prohibition_Exceptions | 2026-12-13 |
| Economy | [West Philadelphia Promise Zone](https://opendataphilly.org/datasets/west-philadelphia-promise-zone/) | City of Philadelphia | Philadelphia_Promise_Zone | 2026-12-13 |
| Education | [Philadelphia Universities and Colleges](https://opendataphilly.org/datasets/philadelphia-universities-and-colleges/) | City of Philadelphia | Universities_Colleges | 2026-12-13 |
| Education | [Schools](https://opendataphilly.org/datasets/schools/) | City of Philadelphia | Schools | 2026-12-13 |
| Education | [Schools Parcels](https://opendataphilly.org/datasets/schools-parcels/) | City of Philadelphia | Schools_Parcels | 2026-12-13 |
| Education | [Tobacco-Free School Zones](https://opendataphilly.org/datasets/tobacco-free-school-zones/) | City of Philadelphia | ParcelsIntersectTobFreeZone, TobFreeSchoolZones | 2026-12-15 |
| Elections / Politics | [Voter Election Registration and Turnout](https://opendataphilly.org/datasets/voter-turnout/) | City of Philadelphia | election_turnout_city, election_turnout_division, election_turnout_ward, election_turnout_ward_rank_5 | 2026-12-13 |
| Environment | [311 Abandoned Vehicles by Hex Bins](https://opendataphilly.org/datasets/311-abandoned-vehicles-by-hex-bin/) | City of Philadelphia | hex_abandoned_vehicles | R/P1D |
| Environment | [Aerial Photography (imagery)](https://opendataphilly.org/datasets/aerial-photography/) | City of Philadelphia | CityImagery_1996_6in, CityImagery_2000_18in, CityImagery_2004_6in, CityImagery_2005_16in, CityImagery_2008_3in, CityImagery_2009_6in, CityImagery_2010_3in, CityImagery_2011_12in_LEAFON, CityImagery_2012_3in, CityImagery_2014_6in, CityImagery_2015_3in, CityImagery_2016_3in, CityImagery_2017_3in, CityImagery_2018_3in, CityImagery_2019_3in, CityImagery_2020_3in, CityImagery_2022_2in, CityImagery_2023, HistoricBromleyAtlas_1895, HistoricBromleyAtlas_1910, HistoricGMHopkinsAtlas_1875, HistoricHexamerLocherAtlas_1860, HistoricLandUse_1942, HistoricLandUse_1962, Tile_Index_1996, Tile_Index_2000, Tile_Index_2004, Tile_Index_2005, Tile_Index_2008, Tile_Index_2010, Tile_Index_2011, Tile_Index_2012, Tile_Index_2014, Tile_Index_2015, Tile_Index_2016_3in, Tile_Index_2017_3in, Tile_Index_2018, Tile_Index_2019, Tile_Index_2020, Tile_index_2009 | 2026-12-13 |
| Environment | [ARCHIVED: 2007-2015 Litter Index](https://opendataphilly.org/datasets/archived-2007-2015-litter-index/) | City of Philadelphia | Litter_Index, Litter_Index_before_2015 | 2026-12-13 |
| Environment | [Big Belly Waste Baskets (Trash Bins)](https://opendataphilly.org/datasets/big-belly-waste-baskets-trash-bins/) | City of Philadelphia | WasteBaskets_Big_Belly | 2026-12-13 |
| Environment | [Citywide Cleaning Program Tasks](https://opendataphilly.org/datasets/citywide-cleaning-program/) | City of Philadelphia | citywidecleaningprogramtasks | 2026-12-13 |
| Environment | [Cleaned Water Inlets by Hex Bin](https://opendataphilly.org/datasets/pwd-inlets-cleaned/) | City of Philadelphia | hex_water_inlets |  |
| Environment | [Combined Sewer Service Area](https://opendataphilly.org/datasets/combined-sewer-service-area/) | City of Philadelphia | Combined_Sewer_Service_Area | 2026-12-13 |
| Environment | [Community Compost Network Site](https://opendataphilly.org/datasets/community-compost-network-site/) | City of Philadelphia | Community_Compost_Network_Site | 2026-12-13 |
| Environment | [Dams](https://opendataphilly.org/datasets/dams/) | City of Philadelphia | DAMS | 2026-12-13 |
| Environment | [FEMA Flood Plain](https://opendataphilly.org/datasets/fema-flood-plain/) | City of Philadelphia | FEMA_100_Flood_Plain_2007, FEMA_100_flood_Plain, FEMA_500_Flood_Plain, FEMA_500_Flood_Plain_2007, fema_floodplain_2023 | 2026-12-13 |
| Environment | [Green Stormwater Infrastructure Planning Districts](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-planning-districts/) | City of Philadelphia | GSI_Planning_Districts | 2026-12-13 |
| Environment | [Green Stormwater Infrastructure Private Projects](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-private-projects/) | City of Philadelphia | GSI_Private_Projects_Regs, GSI_Private_Projects_Retrofit | 2026-12-13 |
| Environment | [Green Stormwater Infrastructure Public Projects](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-public-projects/) | City of Philadelphia | GSI_Public_Projects_Point, GSI_Public_Projects_Street | 2026-12-13 |
| Environment | [Hydrology](https://opendataphilly.org/datasets/hydrology/) | City of Philadelphia | Hydrographic_Features_Arc, Hydrographic_Features_Poly | 2026-12-13 |
| Environment | [LandCare Program](https://opendataphilly.org/datasets/landcare-program/) | City of Philadelphia | phs_landcare | 2026-12-13 |
| Environment | [Large Building Energy Benchmarking Data](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/) | City of Philadelphia | Properties_Not_Reported_2018, Properties_Not_Reported_2019, Properties_Not_Reported_2020, Properties_Not_Reported_2021, Properties_Not_Reported_2022, Properties_Reported_2018, Properties_Reported_2019, Properties_Reported_2020, Properties_Reported_2021, Properties_Reported_2022, properties_not_reported_2023, properties_not_reported_2024, properties_reported_2023, properties_reported_2024 | 2026-12-13 |
| Environment | [Leaf Dropoff Sites](https://opendataphilly.org/datasets/leaf-dropoff-sites/) | City of Philadelphia | Leaf_Dropoff_Sites | 2026-12-13 |
| Environment | [Litter Index](https://opendataphilly.org/datasets/litter-index/) | City of Philadelphia | Litter_Index_Blocks, Litter_Index_Neighborhoods, Litter_Index_Surveys | 2026-12-13 |
| Environment | [Major Watersheds - Philadelphia](https://opendataphilly.org/datasets/pwd-major-watersheds-philadelphia/) | City of Philadelphia | Major_Watersheds_Phila | 2026-12-13 |
| Environment | [Major Watersheds - Regional](https://opendataphilly.org/datasets/pwd-major-watersheds-regional/) | City of Philadelphia | Major_Watersheds_Regional | 2026-12-13 |
| Environment | [Parks & Recreation Program Sites](https://opendataphilly.org/datasets/ppr-program-sites/) | City of Philadelphia | PPR_Program_Sites | 2026-12-13 |
| Environment | [Parks and Recreation (PPR) Trails](https://opendataphilly.org/datasets/ppr-trails/) | City of Philadelphia | PPR_Trails | 2026-12-13 |
| Environment | [Philadelphia Historic Maps](https://opendataphilly.org/datasets/historic-maps/) | City of Philadelphia | HistoricBromleyAtlas_1895, HistoricBromleyAtlas_1910, HistoricGMHopkinsAtlas_1875, HistoricHexamerLocherAtlas_1860, HistoricLandUse_1942, HistoricLandUse_1962 |  |
| Environment | [PPR Friends Group](https://opendataphilly.org/datasets/ppr-friends-group/) | City of Philadelphia | PPR_Friends_Groups | 2026-12-13 |
| Environment | [PPR Swimming Pools](https://opendataphilly.org/datasets/ppr-swimming-pools/) | City of Philadelphia | PPR_Swimming_Pools | 2026-12-13 |
| Environment | [PPR Tree Canopy](https://opendataphilly.org/datasets/ppr-tree-canopy/) | City of Philadelphia | TreeCanopyChange_2008_2018 | 2026-12-13 |
| Environment | [PWD Geotechnical Tests](https://opendataphilly.org/datasets/pwd-geotechnical-tests/) | City of Philadelphia | GeotechnicalTest | 2026-12-13 |
| Environment | [PWD Sewersheds](https://opendataphilly.org/datasets/pwd-sewersheds/) | City of Philadelphia | Sewersheds | 2026-12-13 |
| Environment | [PWD Stormwater Billing Parcels](https://opendataphilly.org/datasets/pwd-stormwater-billing-parcels/) | City of Philadelphia | PWD_PARCELS | 2026-12-13 |
| Environment | [PWD Stream Sampling Locations](https://opendataphilly.org/datasets/pwd-stream-sampling-locations/) | City of Philadelphia | StreamSamplingLocations | 2026-12-13 |
| Environment | [Rain Barrels](https://opendataphilly.org/datasets/pwd-rain-barrels/) | City of Philadelphia | RainBarrel_Installed | 2026-12-13 |
| Environment | [Rain Check Installation Sites](https://opendataphilly.org/datasets/pwd-rain-check-installation-sites/) | City of Philadelphia | RainCheck_Installed | 2026-12-13 |
| Environment | [Rain Gauges](https://opendataphilly.org/datasets/pwd-rain-gauges/) | City of Philadelphia | RAINGAUGES | 2026-12-13 |
| Environment | [Recycling Diversion Rate](https://opendataphilly.org/datasets/recycling-diversion-rate/) | City of Philadelphia | Recycling_Diversion_Rate | 2026-12-13 |
| Environment | [Registered Community Gardens](https://opendataphilly.org/datasets/registered-community-gardens/) | City of Philadelphia | Registered_Community_Gardens | 2026-12-13 |
| Environment | [Sanitation Areas](https://opendataphilly.org/datasets/sanitation-areas/) | City of Philadelphia | Sanitation_Areas | 2026-12-13 |
| Environment | [Sanitation Collection Day Boundary](https://opendataphilly.org/datasets/sanitation-collection-day-boundary/) | City of Philadelphia | Rubbish_Recyc_Coll_Bnd, Rubbish_Recyc_Coll_Bnd_Arcs | 2026-12-13 |
| Environment | [Sanitation Convenience Centers](https://opendataphilly.org/datasets/sanitation-convenience-centers/) | City of Philadelphia | Sanitation_Convenience_Centers | 2026-12-13 |
| Environment | [Stormwater Management Practice Polygons](https://opendataphilly.org/datasets/pwd-stormwater-management-practice-polygons/) | City of Philadelphia | GSI_SMP_TYPES | 2026-12-13 |
| Environment | [Stormwater Outfalls](https://opendataphilly.org/datasets/pwd-stormwater-outfalls/) | City of Philadelphia | OUTFALLS | 2026-12-13 |
| Environment | [Topographic Change in Philadelphia](https://opendataphilly.org/datasets/topographic-change-in-philadelphia/) | US Geological Survey | USGSPhillyTopographic | 2026-12-13 |
| Environment | [Urban Agriculture Projects](https://opendataphilly.org/datasets/ppr-urban-agriculture-projects/) | City of Philadelphia | PPR_Urban_Agriculture_Projects | 2026-12-13 |
| Environment | [Water Department Grants Disbursed](https://opendataphilly.org/datasets/pwd-water-department-grants-disbursed/) | City of Philadelphia | GSI_SoakItUp_Adoption_Sites | 2026-12-13 |
| Environment | [Watercourses Designated for Protection](https://opendataphilly.org/datasets/pwd-watercourses-designated-for-protection/) | City of Philadelphia | Zoning_Hydrology_Line_2012, Zoning_Hydrology_Poly_2012 | 2026-12-13 |
| Environment | [Wire Waste Baskets (Trash Bins)](https://opendataphilly.org/datasets/wire-waste-baskets-trash-bins/) | City of Philadelphia | WasteBaskets_Wire | 2026-12-13 |
| Food | [Farmers' Market Locations](https://opendataphilly.org/datasets/farmers-markets-locations/) | City of Philadelphia | Farmers_Markets | 2026-12-13 |
| Food | [Women, Infants & Children (WIC) Offices](https://opendataphilly.org/datasets/women-infants-children-wic-offices/) | City of Philadelphia | WIC_Offices | 2026-12-13 |
| Health / Human Services | [30K Housing Units by Zip Code](https://opendataphilly.org/datasets/home-initiatve-housing-units-by-zip/) | City of Philadelphia | enforcement_actions | 2026-12-17 |
| Health / Human Services | [Air Monitoring Stations](https://opendataphilly.org/datasets/air-monitoring-stations/) | City of Philadelphia | Air_Monitoring_Stations | 2026-12-13 |
| Health / Human Services | [ARCHIVED: Healthy Chinese Takeout](https://opendataphilly.org/datasets/healthy-chinese-takeout/) | City of Philadelphia | Health_Chi_Takeout | 2026-12-13 |
| Health / Human Services | [City-Owned Public Lactation Spaces](https://opendataphilly.org/datasets/lactation-spaces/) | City of Philadelphia | city_lactation_spaces_public | 2026-12-13 |
| Health / Human Services | [Condom Distribution Sites](https://opendataphilly.org/datasets/condom-distribution-sites/) | City of Philadelphia | Condom_distribution_sites | 2026-12-13 |
| Health / Human Services | [COVID Deaths](https://opendataphilly.org/datasets/covid-deaths/) | City of Philadelphia | covid_deaths_by_week | 2026-12-15 |
| Health / Human Services | [COVID Hospitalizations](https://opendataphilly.org/datasets/covid-hospitalizations/) | City of Philadelphia | covid_hospitalizations_by_week | 2026-12-13 |
| Health / Human Services | [Flu Shot Clinic Schedule and Locations](https://opendataphilly.org/datasets/flu-shot-clinic-schedule-and-locations/) | City of Philadelphia | Flu_shot | 2026-12-13 |
| Health / Human Services | [Free Wi-Fi Locations](https://opendataphilly.org/datasets/free-wifi/) | City of Philadelphia | free_city_wifi_locations | 2026-12-13 |
| Health / Human Services | [Health Centers](https://opendataphilly.org/datasets/health-centers/) | City of Philadelphia | Health_Centers | 2026-12-13 |
| Health / Human Services | [Healthy Start Community Resource Centers](https://opendataphilly.org/datasets/healthy-start-community-resource-centers/) | City of Philadelphia | Healthy_Start_CRCs | 2026-12-13 |
| Health / Human Services | [Heat Vulnerability by Census Tract](https://opendataphilly.org/datasets/heat-vulnerability-by-census-tract/) | City of Philadelphia | heat_vulnerability_ct | 2026-12-13 |
| Health / Human Services | [HIV Testing Sites](https://opendataphilly.org/datasets/hiv-testing-sites/) | City of Philadelphia | HIV_TESTING_SITES | 2026-12-13 |
| Health / Human Services | [Kensington Commerce Grants by Hex Bin](https://opendataphilly.org/datasets/kensington-commerce-grants-by-hex/) | City of Philadelphia | economic_opportunity_kensington_map | 2026-10-28 |
| Health / Human Services | [Narcan Administrations By ZIP Code](https://opendataphilly.org/datasets/narcan-administrations/) | City of Philadelphia | stat360_narcan_administrations | R/P1Y |
| Health / Human Services | [Narcotics Activity Hex Centroids](https://opendataphilly.org/datasets/narcotics-activity-hex-centroids/) | City of Philadelphia | narcotics_hex_centroids | R/P1M |
| Health / Human Services | [Neighborhood Resources](https://opendataphilly.org/datasets/neighborhood-resources/) | City of Philadelphia | NeighborhoodResources | 2026-12-13 |
| Health / Human Services | [OCF Assets Kensington](https://opendataphilly.org/datasets/ocf-assets-kensington/) | City of Philadelphia | ocf_assets_kensington | 2026-07-30 |
| Health / Human Services | [OHS Point-in-Time (PIT) Zones](https://opendataphilly.org/datasets/ohs-point-in-time-zones/) | City of Philadelphia | ohs_pit_zones | 2026-10-03 |
| Health / Human Services | [Overdose deaths and outreach by ZIP code](https://opendataphilly.org/datasets/phillystat360-overdose-deaths-by-zip/) | City of Philadelphia | overdose_deaths_oru_canvassing_zipcode |  |
| Health / Human Services | [Philadelphia Free Food and Meal Sites](https://opendataphilly.org/datasets/free-food-and-meal-sites/) | City of Philadelphia | free_meal_sites | 2026-12-13 |
| Health / Human Services | [Philadelphia Hospitals](https://opendataphilly.org/datasets/philadelphia-hospitals/) | City of Philadelphia | Hospitals | 2026-12-13 |
| Health / Human Services | [Philadelphia Vital Statistics - Mortality (Deaths)](https://opendataphilly.org/datasets/philadelphia-vital-statistics-mortality-deaths/) | City of Philadelphia | Vital_Mortality_Cty, Vital_Mortality_PD | 2026-12-13 |
| Health / Human Services | [Philadelphia Vital Statistics - Natality (Births)](https://opendataphilly.org/datasets/philadelphia-vital-statistics-natality-births/) | City of Philadelphia | Vital_Natality_Cty, Vital_Natality_PD | 2026-12-13 |
| Health / Human Services | [Philadelphia Vital Statistics - Population Metrics](https://opendataphilly.org/datasets/philadelphia-vital-statistics-population-metrics/) | City of Philadelphia | Vital_Population_CT, Vital_Population_Cty, Vital_Population_PD | 2026-12-13 |
| Health / Human Services | [Philadelphia Vital Statistics - Social Determinants of Health (SDOH)](https://opendataphilly.org/datasets/philadelphia-vital-statistics-social-determinants-of-health-sdoh/) | City of Philadelphia | Vital_Social_Determinants_Cty, Vital_Social_Determinants_PD | 2026-12-13 |
| Health / Human Services | [PPR Playstreets Locations](https://opendataphilly.org/datasets/ppr-playstreets-locations/) | City of Philadelphia | PPR_Playstreets_Locations, ppr_play_streets_centerline | 2026-12-13 |
| Health / Human Services | [PrEP Providers](https://opendataphilly.org/datasets/prep-providers/) | City of Philadelphia | PrEP_PROVIDERS | 2026-12-13 |
| Health / Human Services | [Ryan White HIV Treatment Centers](https://opendataphilly.org/datasets/ryan-white-hiv-treatment-centers/) | City of Philadelphia | RW_HIV_Treatment_Centers | 2026-12-13 |
| Health / Human Services | [Sharps Drop Boxes](https://opendataphilly.org/datasets/sharps-drop-boxes/) | City of Philadelphia | Sharps_Drop_Boxes | 2026-12-13 |
| Health / Human Services | [Tobacco Retailer Density Caps](https://opendataphilly.org/datasets/tobacco-retailer-density-caps/) | City of Philadelphia | TobRetailerDensityCaps | 2026-12-13 |
| Health / Human Services | [Vision Zero High Injury Network](https://opendataphilly.org/datasets/vision-zero-high-injury-network/) | City of Philadelphia | high_injury_network_2025 | 2026-12-13 |
| Health and Human Services | [Community Engagement Hex Bins](https://opendataphilly.org/datasets/community-engagement-by-hex-bin/) | City of Philadelphia | hex_community_engagement | 2026-12-13 |
| Health and Human Services | [Mini City Halls Locations](https://opendataphilly.org/datasets/mini-city-halls/) | City of Philadelphia | mini_city_halls | 2026-12-13 |
| Parks / Recreation | [Bike Network - Supporting Datasets](https://opendataphilly.org/datasets/bike-network-supporting-datasets/) | City of Philadelphia | PhiladelphiaBikeNetwork_SupportingDatasets | 2026-12-13 |
| Parks / Recreation | [Police Athletic League (PAL) Centers](https://opendataphilly.org/datasets/police-athletic-league-pal-centers/) | City of Philadelphia | PAL_Centers | 2026-12-13 |
| Parks / Recreation | [PPR Boat Launches](https://opendataphilly.org/datasets/ppr-boat-launches/) | City of Philadelphia | PPR_Boat_Launches | 2026-12-13 |
| Parks / Recreation | [PPR Hydration Stations](https://opendataphilly.org/datasets/ppr-hydration-stations/) | City of Philadelphia | PPR_Hydration_Stations | 2026-12-13 |
| Parks / Recreation | [PPR Playgrounds](https://opendataphilly.org/datasets/ppr-playgrounds/) | City of Philadelphia | PPR_Playgrounds | 2026-12-13 |
| Parks / Recreation | [PPR Properties](https://opendataphilly.org/datasets/ppr-properties/) | City of Philadelphia | PPR_Properties | 2026-12-13 |
| Parks / Recreation | [PPR Spraygrounds](https://opendataphilly.org/datasets/ppr-spraygrounds/) | City of Philadelphia | PPR_Spraygrounds | 2026-12-13 |
| Planning / Zoning | [Choice Neighborhoods](https://opendataphilly.org/datasets/choice-neighborhoods/) | City of Philadelphia | ChoiceNeighborhoods | 2026-12-13 |
| Planning / Zoning | [Complete Streets](https://opendataphilly.org/datasets/complete-streets/) | City of Philadelphia | CompleteStreetsTypesStndrds | 2026-12-13 |
| Planning / Zoning | [Department of Records Easements](https://opendataphilly.org/datasets/department-of-records-easement/) | City of Philadelphia | DOR_Easement | 2026-12-13 |
| Planning / Zoning | [Historic Streets](https://opendataphilly.org/datasets/historic-streets/) | City of Philadelphia | Historic_Streets, Historic_Streets_Poly | 2026-12-13 |
| Planning / Zoning | [Licenses and Inspections District Offices](https://opendataphilly.org/datasets/licenses-and-inspections-district-offices/) | City of Philadelphia | LI_DISTRICT_OFFICES | 2026-12-13 |
| Planning / Zoning | [Licenses and Inspections: Outstanding Fees and Fines](https://opendataphilly.org/datasets/licenses-and-inspections-outstanding-fees-fines/) | City of Philadelphia | outstanding_case_fees | R/P1D |
| Planning / Zoning | [Outdoor Advertising](https://opendataphilly.org/datasets/outdoor-advertising/) | City of Philadelphia | LI_OUTDOOR_ADVERTISING | 2026-12-13 |
| Planning / Zoning | [Planning Districts](https://opendataphilly.org/datasets/planning-districts/) | City of Philadelphia | Planning_Districts | 2026-12-13 |
| Planning / Zoning | [Registered Community Organizations (RCO) Boundaries](https://opendataphilly.org/datasets/registered-community-organizations-rco-boundaries/) | City of Philadelphia | Zoning_RCO | 2026-12-13 |
| Planning / Zoning | [Sidewalk Cafe By-Right Area](https://opendataphilly.org/datasets/streets-sidewalk-cafe-by-right-area/) | City of Philadelphia | By_Right_Area_Sidewalk_Cafe | 2026-12-13 |
| Planning / Zoning | [Street Legal Cards](https://opendataphilly.org/datasets/street-legal-cards/) | City of Philadelphia | Legal_Cards | 2026-12-13 |
| Planning / Zoning | [Street Name Alias List](https://opendataphilly.org/datasets/street-name-alias-list/) | City of Philadelphia | ALIAS_LIST | 2026-12-13 |
| Planning / Zoning | [Traffic Preventative Maintenance Districts](https://opendataphilly.org/datasets/traffic-preventative-maintenance-districts/) | City of Philadelphia | Traf_PM_Dist, Traf_PM_Dist_arc | 2026-12-13 |
| Planning / Zoning | [Vacant Property Indicators Percentage by Block](https://opendataphilly.org/datasets/vacant-property-indicators-percentage-by-block/) | City of Philadelphia | Vacant_Block_Percent_Building, Vacant_Block_Percent_Combined, Vacant_Block_Percent_Land | 2026-12-13 |
| Planning / Zoning | [Zoning Steep Slope Protected Area](https://opendataphilly.org/datasets/zoning-steep-slope-protected-area/) | City of Philadelphia | Zoning_SteepSlopeProtectArea_r | 2026-12-13 |
| Public Safety | [2009-2012 Police Advisory Commission Complaints](https://opendataphilly.org/datasets/2009-2012-police-advisory-commission-complaints/) | City of Philadelphia | PAC_Complaints_2009_2012 | 2026-12-13 |
| Public Safety | [911 Emergency Calls by Hex Bins](https://opendataphilly.org/datasets/911-calls-by-hex-bin/) | City of Philadelphia | hex_911_calls | 2026-12-13 |
| Public Safety | [Bus Shelters](https://opendataphilly.org/datasets/bus-shelters/) | City of Philadelphia | bus_transit_shelters |  |
| Public Safety | [Commerce Safety and Emergency Grants by Hex Bin](https://opendataphilly.org/datasets/community-safety-grants-hex/) | City of Philadelphia | hex_commerce_safety_and_emergency_grants | 2026-08-28 |
| Public Safety | [Correctional Facilities Locations](https://opendataphilly.org/datasets/correctional-facilities-locations/) | City of Philadelphia | Correctional_Facilities, Correctional_Pts | 2026-12-13 |
| Public Safety | [Courts](https://opendataphilly.org/datasets/courts/) | City of Philadelphia | Courts | 2026-12-15 |
| Public Safety | [Crashes data](https://opendataphilly.org/datasets/crashes/) | City of Philadelphia | COLLISION_CRASH_2016_2020, collision_crash_2018_2022, collision_crash_2019_2023, collision_crash_2020_2024 | 2026-12-13 |
| Public Safety | [Fire Department Facilities](https://opendataphilly.org/datasets/fire-department-facilities/) | City of Philadelphia | Fire_Dept_Facilities | 2026-12-13 |
| Public Safety | [Licenses and Inspections Unsafe Property Complaints by Hex Bins](https://opendataphilly.org/datasets/unsafe-property-by-hex-bin/) | City of Philadelphia | hex_unsafe_complaints | 2026-12-06 |
| Public Safety | [OPS Anti Violence and Overdose Prevention Grants](https://opendataphilly.org/datasets/ops-anti-violence-and-overdose-prevention-grants/) | City of Philadelphia | ops_all_grant_awards_data, ops_grants_service_areas | 2026-05-08 |
| Public Safety | [Police Districts](https://opendataphilly.org/datasets/police-districts/) | City of Philadelphia | Boundaries_District | 2026-12-13 |
| Public Safety | [Police Divisions](https://opendataphilly.org/datasets/police-divisions/) | City of Philadelphia | Boundaries_Division |  |
| Public Safety | [Police Stations](https://opendataphilly.org/datasets/police-stations/) | City of Philadelphia | Police_Stations | 2026-12-13 |
| Public Safety | [PPR Help Locators](https://opendataphilly.org/datasets/ppr-help-locators/) | City of Philadelphia | ppr_help_locators | 2026-12-13 |
| Public Safety | [School Crossing Guards Locations](https://opendataphilly.org/datasets/school-crossing-guard-locations/) | City of Philadelphia | School_Crossing_Guards | 2026-12-13 |
| Public Safety | [Traffic Calming Devices by Hexbins](https://opendataphilly.org/datasets/traffic-calming-devices-by-hex-bins/) | City of Philadelphia | hex_traffic_calming | 2026-12-13 |
| Public Safety | [World Meeting of Families Secure Perimeter](https://opendataphilly.org/datasets/world-meeting-of-families-secure-perimeter/) | City of Philadelphia | Secure_Perimeter_WMoF | 2026-12-13 |
| Public Safety | [World Meeting of Families Secure Vehicle Perimeter](https://opendataphilly.org/datasets/world-meeting-of-families-secure-vehicle-perimeter/) | City of Philadelphia | Secure_Vehicle_Perimeter_WMoF | 2026-12-13 |
| Real Estate / Land Records | [Market Value Assessment (MVA)](https://opendataphilly.org/datasets/market-value-assessment/) | City of Philadelphia | mva_2023 | 2026-12-13 |
| Real Estate / Land Records | [Vacant Lot Cleanups](https://opendataphilly.org/datasets/vacant-lot-cleanups/) | City of Philadelphia | clip_vacant_lot_abatements |  |
| Transportation | [Arterial Streets](https://opendataphilly.org/datasets/arterial-streets/) | City of Philadelphia | Streets_Arterials | 2026-12-13 |
| Transportation | [Bridge Locations](https://opendataphilly.org/datasets/bridge-locations/) | City of Philadelphia | Bridge_Locations | 2026-12-13 |
| Transportation | [City Owned Bridges](https://opendataphilly.org/datasets/city-owned-bridges/) | City of Philadelphia | City_Owned_Bridges | 2026-12-13 |
| Transportation | [Curbs](https://opendataphilly.org/datasets/curbs/) | City of Philadelphia | Curbs, Curbs_No_Cartways, curblines | 2026-12-13 |
| Transportation | [Existing Trails](https://opendataphilly.org/datasets/existing-trails/) | City of Philadelphia | Existing_Trails |  |
| Transportation | [Highway Districts](https://opendataphilly.org/datasets/highway-districts/) | City of Philadelphia | Highway_Districts, Highway_Districts_arc | 2026-12-13 |
| Transportation | [Highway Sections](https://opendataphilly.org/datasets/highway-sections/) | City of Philadelphia | Highway_Sections | 2026-12-13 |
| Transportation | [Highway Subsections](https://opendataphilly.org/datasets/highway-subsections/) | City of Philadelphia | Highway_Subsections, Highway_Subsections_arc | 2026-12-13 |
| Transportation | [Intersection Controls](https://opendataphilly.org/datasets/intersection-controls/) | City of Philadelphia | Intersection_Controls | 2026-12-13 |
| Transportation | [Paving Plan](https://opendataphilly.org/datasets/paving-plan/) | City of Philadelphia | PavingPlan2015 | 2026-12-13 |
| Transportation | [Railroad Lines](https://opendataphilly.org/datasets/railroad-lines/) | City of Philadelphia | Rail | 2026-12-13 |
| Transportation | [Snow Emergency Routes](https://opendataphilly.org/datasets/snow-emergency-routes/) | City of Philadelphia | SNOW_EMERGENCY_ROUTES | 2026-12-13 |
| Transportation | [Street Lane Closure Emergency Utility Network](https://opendataphilly.org/datasets/street-lane-closure-emergency-utility-network/) | City of Philadelphia | LaneClosure_EUN_XY | 2026-12-13 |
| Transportation | [Street Lane Closures](https://opendataphilly.org/datasets/street-lane-closures/) | City of Philadelphia | LaneClosure_Master | 2026-12-13 |
| Transportation | [Streets Composite Layer](https://opendataphilly.org/datasets/streets-composite-layer/) | City of Philadelphia | composite | 2026-12-13 |
| Transportation | [Traffic Calming Devices](https://opendataphilly.org/datasets/traffic-calming/) | City of Philadelphia | traffic_calming_devices | 2026-12-13 |
| Transportation | [Traffic Districts](https://opendataphilly.org/datasets/traffic-districts/) | City of Philadelphia | Traffic_Districts, Traffic_Districts_arc | 2026-12-13 |
| Transportation | [World Meeting of Families Traffic Box](https://opendataphilly.org/datasets/world-meeting-of-families-traffic-box/) | City of Philadelphia | WMoF_TrafficBox | 2026-12-13 |

## Route: carto

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Arts / Culture / History | [Percent for Art Locations](https://opendataphilly.org/datasets/percent-for-art-locations/) | City of Philadelphia | percent_for_art_public | 2026-12-13 |
| Arts / Culture / History | [Philadelphia Registered Historic Districts](https://opendataphilly.org/datasets/philadelphia-registered-historic-districts/) | City of Philadelphia | historicdistricts_local | 2026-12-15 |
| Arts / Culture / History | [Philadelphia Registered Historic Properties](https://opendataphilly.org/datasets/philadelphia-registered-historic-properties/) | City of Philadelphia | historic_sites_philreg | 2026-12-15 |
| Budget / Finance | [City Employee Earnings](https://opendataphilly.org/datasets/city-employee-earnings/) | City of Philadelphia | employee_earnings | 2026-12-13 |
| Budget / Finance | [City Operating Budget](https://opendataphilly.org/datasets/city-operating-budget/) | City of Philadelphia | operating_budget_fy_2015_adopted, operating_budget_fy_2015_current_estimate, operating_budget_fy_2016_adopted, operating_budget_fy_2016_proposed, operating_budget_fy_2017_proposed, operating_budget_fy_2018_proposed, operating_budget_fy_2019_proposed | 2026-12-13 |
| Budget / Finance | [City-Registered Local Businesses](https://opendataphilly.org/datasets/city-registered-local-businesses/) | City of Philadelphia | registered_local_businesses | 2026-12-13 |
| Budget / Finance | [Civil Service Positions Details](https://opendataphilly.org/datasets/civil-service-positions-details/) | City of Philadelphia | hr_job_class, hr_pay_range | 2026-12-13 |
| Budget / Finance | [Homes Saved](https://opendataphilly.org/datasets/homes-saved/) | City of Philadelphia | homes_saved | 2026-12-13 |
| Budget / Finance | [Philadelphia Beverage Tax Registered Distributors and Dealers](https://opendataphilly.org/datasets/philadelphia-beverage-tax-registered-distributors-and-dealers/) | City of Philadelphia | beverage_tax_registration_data | 2026-12-15 |
| Budget / Finance | [Residency Waivers](https://opendataphilly.org/datasets/residency-waivers/) | City of Philadelphia | hr_residency_waiver | 2026-12-13 |
| Economy | [Business Technical Support Resources](https://opendataphilly.org/datasets/business-technical-support-resources/) | City of Philadelphia | business_technical_support | 2026-12-13 |
| Economy | [COVID Tests and Cases](https://opendataphilly.org/datasets/covid-tests-and-cases/) | City of Philadelphia | covid_cases_by_age, covid_cases_by_date, covid_cases_by_outcome, covid_cases_by_race, covid_cases_by_sex, covid_cases_by_zip | 2026-12-13 |
| Economy | [COVID-19 Vaccinations](https://opendataphilly.org/datasets/covid-19-vaccinations/) | City of Philadelphia | covid_vaccine_totals, covid_vaccines_by_age, covid_vaccines_by_census_tract, covid_vaccines_by_date, covid_vaccines_by_race, covid_vaccines_by_sex, covid_vaccines_by_zip, covid_vaccines_by_zip_date | 2026-12-13 |
| Economy | [Economic Opportunity Plans](https://opendataphilly.org/datasets/economic-opportunity-plans/) | City of Philadelphia | eop_avi_nonpubworks_pubprop_streets_water, eop_ohcd_pidc, eop_private_np | 2026-12-13 |
| Economy | [Licenses and Inspections Commercial Activity Licenses](https://opendataphilly.org/datasets/licenses-and-inspections-commercial-activity-licenses/) | City of Philadelphia | com_act_licenses | 2026-12-13 |
| Economy | [OEO Registry of Certified Minority/Women/Disable Owned Business Enterprises](https://opendataphilly.org/datasets/oeo-registry-of-certified-minoritywomendisable-owned-business-enterprises/) | City of Philadelphia | oeo_registry | 2026-12-13 |
| Education | [Philadelphia Child Blood Lead Levels](https://opendataphilly.org/datasets/philadelphia-child-blood-lead-levels/) | City of Philadelphia | child_blood_lead_levels_by_ct, child_blood_lead_levels_by_zip | 2026-12-13 |
| Education | [Philadelphia ESL (English as a Second Language) Class Locations](https://opendataphilly.org/datasets/philadelphia-esl-english-as-a-second-language-class-locations/) | City of Philadelphia | esl_class_locations | 2026-12-13 |
| Elections / Politics | [Campaign Finance Reports](https://opendataphilly.org/datasets/campaign-finance-reports/) | City of Philadelphia | campfin_balances, campfin_contributions, campfin_expenditures, campfin_summary, campfin_transactions, campfin_unpaid_debts | 2026-12-13 |
| Elections / Politics | [Election Board Who Worked on Election Day](https://opendataphilly.org/datasets/election-board-who-worked-on-election-day/) | City of Philadelphia | election_worker_general | 2026-12-13 |
| Environment | [Big Belly Trash Bin Usage](https://opendataphilly.org/datasets/big-belly-trash-bin-usage/) | City of Philadelphia | big_belly_trash_bin_usage | 2026-12-13 |
| Environment | [Neighborhood Energy Centers](https://opendataphilly.org/datasets/neighborhood-energy-centers/) | City of Philadelphia | neighborhood_energy_centers | 2026-12-13 |
| Environment | [PPR Adult Exercise Equipment](https://opendataphilly.org/datasets/ppr-adult-exercise-equipment/) | City of Philadelphia | ppr_adult_exercise_equipment | 2026-12-13 |
| Environment | [PPR Picnic Sites](https://opendataphilly.org/datasets/ppr-picnic-sites/) | City of Philadelphia | ppr_picnic_sites | 2026-12-13 |
| Environment | [PWD Customer Service Calls](https://opendataphilly.org/datasets/pwd-customer-service-calls/) | City of Philadelphia | pwd_customer_service_calls | 2026-12-13 |
| Environment | [RecycleBank Participation](https://opendataphilly.org/datasets/recyclebank-participation/) | City of Philadelphia | recyclebank_participation | 2026-12-13 |
| Environment | [Recycling and Donations Resources](https://opendataphilly.org/datasets/recycling-donations-resources/) | City of Philadelphia | recycling_and_donations | 2026-12-13 |
| Environment | [Retrofitted Homes](https://opendataphilly.org/datasets/retrofitted-homes/) | City of Philadelphia | retrofitted_homes | 2026-12-13 |
| Environment | [Streets Dept Code Violation Notices](https://opendataphilly.org/datasets/streets-code-violation-notices/) | City of Philadelphia | streets_code_violation_notices | 2026-12-13 |
| Environment | [Water Inlets](https://opendataphilly.org/datasets/pwd-water-inlets/) | City of Philadelphia | inlets | 2026-12-13 |
| Health / Human Services | [People Released to Philadelphia from Prison & Jail](https://opendataphilly.org/datasets/people-released-to-philadelphia-from-prison-jail/) | City of Philadelphia | pdp_state_releases | 2026-12-13 |
| Health / Human Services | [PPR Tennis Courts](https://opendataphilly.org/datasets/ppr-tennis-courts/) | City of Philadelphia | ppr_tennis_courts | 2026-12-13 |
| Planning / Zoning | [2015 Parking Meter & Kiosk Inventory](https://opendataphilly.org/datasets/parking-meter-kiosk-inventory/) | City of Philadelphia | parking_meter_and_kiosk_inventory | 2026-12-13 |
| Planning / Zoning | [Licenses and Inspections Appeals of Code Violations and Permit Refusals](https://opendataphilly.org/datasets/licenses-and-inspections-appeals-of-code-violations-and-permit-refusals/) | City of Philadelphia | appeals, board_decisions, court_appeals | 2026-12-15 |
| Planning / Zoning | [Licenses and Inspections Clean and Seal](https://opendataphilly.org/datasets/licenses-and-inspections-clean-and-seal/) | City of Philadelphia | clean_seal | 2026-12-13 |
| Planning / Zoning | [Licenses and Inspections Complaints](https://opendataphilly.org/datasets/licenses-and-inspections-complaints/) | City of Philadelphia | complaints | 2026-12-13 |
| Planning / Zoning | [Licenses and Inspections Trade Licenses](https://opendataphilly.org/datasets/licenses-and-inspections-trade-licenses/) | City of Philadelphia | trade_licenses | 2026-12-13 |
| Planning / Zoning | [Licenses and Inspections: Case Investigations](https://opendataphilly.org/datasets/licenses-and-inspections-case-investigations/) | City of Philadelphia | case_investigations | 2026-12-13 |
| Public Safety | [Red Light Cameras](https://opendataphilly.org/datasets/red-light-cameras/) | City of Philadelphia | red_light_camera_locations | 2026-12-13 |
| Public Safety | [Street Centerlines for Vision Zero High Injury Network 2017](https://opendataphilly.org/datasets/street-centerlines-for-vision-zero-high-injury-network-2017/) | City of Philadelphia | streetcenterline_hin | 2026-12-13 |
| Public Safety | [Vehicle & Pedestrian Investigations](https://opendataphilly.org/datasets/vehicle-pedestrian-investigations/) | City of Philadelphia | car_ped_stops | 2026-12-15 |
| Real Estate / Land Records | [Exterior Violation Cleanups](https://opendataphilly.org/datasets/exterior-violation-cleanups/) | City of Philadelphia | exterior_violation_cleanups | 2026-12-13 |
| Transportation | [ARCHIVED: Valet Parking Locations](https://opendataphilly.org/datasets/archived-valet-parking-locations/) | City of Philadelphia | valet_parking_locations | 2026-12-13 |
| Transportation | [Fatal Crashes](https://opendataphilly.org/datasets/fatal-crashes/) | City of Philadelphia | fatal_crashes | 2026-12-13 |
| Transportation | [Parking Violations](https://opendataphilly.org/datasets/parking-violations/) | City of Philadelphia | parking_violations | 2026-12-13 |
| Transportation | [Residential Parking Permit Blocks](https://opendataphilly.org/datasets/residential-parking-permit-blocks/) | City of Philadelphia | residential_parking_permit_blocks | 2026-12-13 |

## Route: file

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Arts / Culture / History | [Speculative Monuments for Philadelphia](https://opendataphilly.org/datasets/speculative-monuments-for-philadelphia/) | Monument Lab | CSV, GEOJSON, KML, SHP | 2026-12-13 |
| Boundaries | [Chester County Building Footprints 2015](https://opendataphilly.org/datasets/chester-cty-buildingfootprints2015/) | Chester County GIS | CSV, GEOJSON, SHP | 2017-08-11 |
| Boundaries | [Chester County County Boundary](https://opendataphilly.org/datasets/chester-cty-county-boundary/) | Chester County GIS | CSV, GEOJSON, SHP | 2019-01-09 |
| Boundaries | [Chester County District Court Locations](https://opendataphilly.org/datasets/chester-cty-district-court-locations/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-02-20 |
| Boundaries | [Chester County Magisterial Districts as of Dec. 1, 2022](https://opendataphilly.org/datasets/chester-cty-magisterial-districts-as-of-dec-1-2022/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-02-20 |
| Boundaries | [Chester County Municipal Boundary](https://opendataphilly.org/datasets/chester-cty-municipal-boundary/) | Chester County GIS | CSV, GEOJSON, SHP | 2022-06-27 |
| Boundaries | [Chester County Municipalities](https://opendataphilly.org/datasets/chester-cty-chester-county-municipalities/) | Chester County GIS | CSV, GEOJSON, SHP | 2023-10-12 |
| Boundaries | [Chester County Parcels](https://opendataphilly.org/datasets/chester-cty-parcels/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-12-07 |
| Boundaries | [Chester County Site Address Points](https://opendataphilly.org/datasets/chester-cty-site-address-points/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-12-07 |
| Boundaries | [Chester County State House Districts](https://opendataphilly.org/datasets/chester-cty-state-house-districts/) | Chester County GIS | CSV, GEOJSON, SHP | 2023-01-18 |
| Boundaries | [Chester County State Senate Districts](https://opendataphilly.org/datasets/chester-cty-state-senate-districts/) | Chester County GIS | CSV, GEOJSON, SHP | 2023-01-18 |
| Boundaries | [Chester County US Congressional Districts](https://opendataphilly.org/datasets/chester-cty-us-congressional-districts/) | Chester County GIS | CSV, GEOJSON, SHP | 2021-11-10 |
| Boundaries | [Chester County Zip Codes](https://opendataphilly.org/datasets/chester-cty-zipcodes/) | Chester County GIS | CSV, GEOJSON, SHP | 2021-11-01 |
| Budget / Finance | [Commodities Contracts](https://opendataphilly.org/datasets/commodities-contracts/) | City of Philadelphia | CSV | 2026-12-13 |
| Budget / Finance | [Philadelphia Budget Data](https://opendataphilly.org/datasets/acouch-philadelphia-budget-data/) | Volunteer | CSV | 2026-06-04 |
| Budget / Finance | [Professional Services Contracts](https://opendataphilly.org/datasets/professional-services-contracts/) | City of Philadelphia | CSV | 2026-12-13 |
| Economy | [COVID Cumulative Historical Snapshots](https://opendataphilly.org/datasets/covid-cumulative-historical-snapshots/) | Ambient Point | CSV | 2026-12-15 |
| Economy | [Enterprise Zones](https://opendataphilly.org/datasets/enterprise-zones/) | City of Philadelphia | SHP | 2026-12-13 |
| Economy | [OpenStreetMap Business Lists](https://opendataphilly.org/datasets/osm-business-lists/) | Get A List Of | CSV, GEOJSON, XLSX | 2026-12-06 |
| Education | [PA School Districts](https://opendataphilly.org/datasets/pa-dot-school-districts/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Education | [Philly School Experience Survey (PSES)](https://opendataphilly.org/datasets/sdp-philly-school-experience-survey/) | School District of Philadelphia | ZIP | 2026-12-13 |
| Education | [Public School Catchment Areas](https://opendataphilly.org/datasets/sdp-school-catchment-areas/) | School District of Philadelphia | SHP | 2026-12-13 |
| Education | [School Catchment Retention Information](https://opendataphilly.org/datasets/sdp-school-catchment-retention/) | School District of Philadelphia | CSV | 2026-05-03 |
| Education | [School District Employees](https://opendataphilly.org/datasets/sdp-district-employees/) | School District of Philadelphia | CSV, ZIP | 2026-12-13 |
| Education | [School District Finances](https://opendataphilly.org/datasets/sdp-district-finances/) | School District of Philadelphia | CSV, ZIP | 2026-12-13 |
| Education | [School District Pre-School Information](https://opendataphilly.org/datasets/sdp-pre-school-information/) | School District of Philadelphia | CSV, XLSX, ZIP | 2026-05-03 |
| Education | [School District PSSA & Keystone Performance](https://opendataphilly.org/datasets/sdp-pssa-keystone-performance/) | School District of Philadelphia | ZIP | 2026-05-03 |
| Education | [School District School Lists](https://opendataphilly.org/datasets/sdp-school-lists/) | School District of Philadelphia | CSV, XLSX | 2026-12-13 |
| Education | [School District School Progress Report Data](https://opendataphilly.org/datasets/sdp-school-progress-report-data/) | School District of Philadelphia | CSV, XSLX, ZIP | 2026-12-13 |
| Education | [School Enrollment and Demographics](https://opendataphilly.org/datasets/sdp-school-enrollment-and-demographics/) | School District of Philadelphia | CSV, XLSX, ZIP | 2026-05-03 |
| Education | [School Meals and Nutrition](https://opendataphilly.org/datasets/sdp-school-meals-and-nutrition/) | School District of Philadelphia | XLSX | 2026-05-03 |
| Education | [School Performance](https://opendataphilly.org/datasets/sdp-school-performance/) | School District of Philadelphia | CSV, XLSX, ZIP | 2026-12-15 |
| Education | [School Selection Information](https://opendataphilly.org/datasets/sdp-school-selection-information/) | School District of Philadelphia | CSV | 2026-05-03 |
| Education | [Youth Risk Behavior Survey (YRBS)](https://opendataphilly.org/datasets/sdp-youth-risk-behavior-survey/) | School District of Philadelphia | XLSX | 2026-05-03 |
| Elections / Politics | [Bullet Voting 2015](https://opendataphilly.org/datasets/bullet-voting-2015/) | City of Philadelphia | CSV | 2026-12-13 |
| Elections / Politics | [Civus: Philadelphia Public Record](https://opendataphilly.org/datasets/civus-philadelphia-public-record/) | Civus | JSON | 2026-12-16 |
| Elections / Politics | [Historic Political Wards & Divisions](https://opendataphilly.org/datasets/historic-political-wards-divisions/) | OpenDataPhilly | SHP | 2026-12-13 |
| Elections / Politics | [PA State House of Representatives Districts](https://opendataphilly.org/datasets/pa-dot-state-house-of-representatives-districts/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Elections / Politics | [PA State Senate Districts](https://opendataphilly.org/datasets/pa-dot-state-senate-districts/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Elections / Politics | [PA U.S. Congressional Districts](https://opendataphilly.org/datasets/pa-dot-congressional-districts/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Elections / Politics | [Philadelphia Code and Home Rule Charter](https://opendataphilly.org/datasets/philadelphia-code-and-home-rule-charter/) | City of Philadelphia | TXT | 2026-12-13 |
| Environment | [Air Quality Index Days](https://opendataphilly.org/datasets/air-quality-index-days/) | City of Philadelphia | CSV | 2026-12-13 |
| Environment | [Chester County FEMA 100 Year Flood Zones](https://opendataphilly.org/datasets/chester-cty-fema-100-year-flood-zones/) | Chester County GIS | CSV, GEOJSON, SHP | 2019-01-09 |
| Environment | [Digital Elevation Model (DEM)](https://opendataphilly.org/datasets/digital-elevation-model-dem/) | City of Philadelphia | GDB | 2026-12-13 |
| Environment | [Flood Hazard Zone Layer](https://opendataphilly.org/datasets/fema-flood-hazard-zone-layer/) | Federal Insurance and Mitigation Administration (FEMA) | SHP | 2026-12-12 |
| Environment | [Impervious Surfaces](https://opendataphilly.org/datasets/impervious-surfaces/) | City of Philadelphia | SHP | 2026-12-13 |
| Environment | [LiDAR-LAS data](https://opendataphilly.org/datasets/lidar-las-data/) | City of Philadelphia | GDB | 2026-12-13 |
| Environment | [Municipal Waste Operations](https://opendataphilly.org/datasets/pa-dep-municipal-waste-operations/) | PA Department of Environmental Protection | GEOJSON, SHP | 2026-12-12 |
| Environment | [PA Drain Pipes](https://opendataphilly.org/datasets/pa-dot-drain-pipes/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Environment | [PA Soil Survey](https://opendataphilly.org/datasets/pa-nrcs-soil-survey/) | Natural Resources Conservation Service | GEOJSON, SHP | 2026-12-13 |
| Environment | [PA Tornadoes, 1950-2004](https://opendataphilly.org/datasets/pa-noaa-tornadoes-1950-2004/) | Storm Prediction Center | CSV, SHP | 2026-12-15 |
| Environment | [Riparian Buffers](https://opendataphilly.org/datasets/riparian-buffers/) | Heritage Conservancy | SHP |  |
| Environment | [Topographic Contours](https://opendataphilly.org/datasets/topographic-contours/) | City of Philadelphia | SHP | 2026-12-13 |
| Health / Human Services | [Community Health Assessment, Philadelphia Department of Public Health](https://opendataphilly.org/datasets/community-health-assessment-philadelphia-department-of-public-health/) | City of Philadelphia | CSV | 2026-12-13 |
| Health / Human Services | [Community Services](https://opendataphilly.org/datasets/community-services/) | Code for Philly | CSV | 2026-12-13 |
| Health / Human Services | [PA Ambulatory Surgical Centers](https://opendataphilly.org/datasets/pa-doh-ambulatory-surgical-centers/) | PA Department of Health | GEOJSON, SHP | 2026-12-12 |
| Health / Human Services | [PA Birth Centers](https://opendataphilly.org/datasets/pa-doh-birth-centers/) | PA Department of Health | GEOJSON, SHP | 2026-12-12 |
| Health / Human Services | [PA Community Mental Health Centers](https://opendataphilly.org/datasets/pa-doh-community-mental-health-facilities/) | PA Department of Health | GEOJSON, SHP | 2026-12-12 |
| Health / Human Services | [PA Drug Alcohol Treatment Facilities](https://opendataphilly.org/datasets/pa-doh-drug-alcohol-treatment-facilities/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Health / Human Services | [PA Home Health Agencies](https://opendataphilly.org/datasets/pa-doh-home-health-agencies/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Health / Human Services | [PA Hospices](https://opendataphilly.org/datasets/pa-doh-hospices/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Health / Human Services | [PA Hospitals](https://opendataphilly.org/datasets/pa-doh-hospitals/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Health / Human Services | [PA Intermediate Care Facilities](https://opendataphilly.org/datasets/pa-doh-intermediate-care-facilities/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Health / Human Services | [PA Medical Marijuana Dispensaries](https://opendataphilly.org/datasets/pa-doh-medical-marijuana-dispensaries/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Health / Human Services | [PA Nursing Homes](https://opendataphilly.org/datasets/pa-doh-nursing-homes/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Health / Human Services | [PA Physical Speech Therapy Facilities](https://opendataphilly.org/datasets/pa-doh-physical-speech-therapy-facilities/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Health / Human Services | [PA Psychiatric Residential Treatment Facilities](https://opendataphilly.org/datasets/pa-doh-psychiatric-residential-treatment-facilities/) | PA Department of Health | GEOJSON, SHP | 2026-12-13 |
| Parks / Recreation | [Chester County Existing Surfaced Trails](https://opendataphilly.org/datasets/chester-cty-existing-surfaced-trails/) | Chester County GIS | CSV, GEOJSON, SHP | 2021-12-16 |
| Parks / Recreation | [Chester County Municipal Recreation](https://opendataphilly.org/datasets/chester-cty-municipal-recreation/) | Chester County GIS | CSV, GEOJSON, SHP | 2020-07-09 |
| Parks / Recreation | [Pennypack Park Trail Map](https://opendataphilly.org/datasets/pennypack-park-trail-map/) | Volunteer | GEOJSON, GEOPARQUET, SHP | 2026-12-13 |
| Parks / Recreation | [Philadelphia Land Cover Raster](https://opendataphilly.org/datasets/philadelphia-land-cover-raster/) | City of Philadelphia | GDB, ZIP | 2026-12-13 |
| Planning / Zoning | [2010 Urbanized Areas Around Chester County PA](https://opendataphilly.org/datasets/chester-cty-2010urbanizedareasaroundchestercountypa/) | Chester County GIS | CSV, GEOJSON, SHP | 2019-01-24 |
| Planning / Zoning | [Chester County Impervious Surface 2015](https://opendataphilly.org/datasets/chester-cty-impervious-surface-2015/) | Chester County GIS | CSV, GEOJSON, SHP | 2021-09-08 |
| Planning / Zoning | [Chester County Proposed Land Development Plans](https://opendataphilly.org/datasets/chester-cty-proposed-land-development-plans/) | Chester County GIS | CSV, GEOJSON, SHP | 2021-08-31 |
| Planning / Zoning | [Historic Zoning Base Maps](https://opendataphilly.org/datasets/historic-philadelphia-zoning/) | OpenDataPhilly | SHP | 2026-12-13 |
| Planning / Zoning | [Philadelphia Neighborhoods](https://opendataphilly.org/datasets/philadelphia-neighborhoods/) | OpenDataPhilly | GEOJSON, GEOPARQUET, SHP | 2026-05-09 |
| Public Safety | [2020 Census to Police District Crosswalk](https://opendataphilly.org/datasets/2020-census-police-district-crosswalk/) | Villanova University | CSV | 2026-12-12 |
| Public Safety | [Chester County ALS Response Territory](https://opendataphilly.org/datasets/chester-cty-als-response-territory/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-01-13 |
| Public Safety | [Chester County Ambulance Stations](https://opendataphilly.org/datasets/chester-cty-ambulance-stations/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-01-09 |
| Public Safety | [Chester County BLS Response Territory](https://opendataphilly.org/datasets/chester-cty-bls-response-territory/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-01-13 |
| Public Safety | [Chester County EMS Response Territory Combined](https://opendataphilly.org/datasets/chester-cty-ems-response-territory-combined/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-01-13 |
| Public Safety | [Chester County Fire ESZ](https://opendataphilly.org/datasets/chester-cty-fire-esz/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-10-21 |
| Public Safety | [Chester County Fire Hydrants](https://opendataphilly.org/datasets/chester-cty-fire-hydrants/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-10-26 |
| Public Safety | [Chester County Fire Response Territory](https://opendataphilly.org/datasets/chester-cty-fire-response-territory/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-10-21 |
| Public Safety | [Chester County Fire Stations](https://opendataphilly.org/datasets/chester-cty-fire-stations/) | Chester County GIS | CSV, GEOJSON, SHP | 2025-03-21 |
| Public Safety | [Chester County Hospitals](https://opendataphilly.org/datasets/chester-cty-hospitals/) | Chester County GIS | CSV, GEOJSON, SHP | 2026-01-09 |
| Public Safety | [Chester County Police Emergency Service Zones](https://opendataphilly.org/datasets/chester-cty-police-emergency-service-zones/) | Chester County GIS | CSV, GEOJSON, SHP | 2025-03-21 |
| Public Safety | [Chester County Police Response Territory](https://opendataphilly.org/datasets/chester-cty-police-response-territory/) | Chester County GIS | CSV, GEOJSON, SHP | 2025-03-21 |
| Public Safety | [Chester County Police Stations](https://opendataphilly.org/datasets/chester-cty-police-stations/) | Chester County GIS | CSV, GEOJSON, SHP | 2025-03-21 |
| Public Safety | [Chester County PSAP Boundary](https://opendataphilly.org/datasets/chester-cty-psap-boundary/) | Chester County GIS | CSV, GEOJSON, SHP | 2024-01-12 |
| Public Safety | [Philadelphia Police Complaint Archive](https://opendataphilly.org/datasets/philadelphia-police-complaint-archive/) | Philly Declaration | CSV | 2026-12-15 |
| Real Estate / Land Records | [Chester County Parcel Frontage Dimensions](https://opendataphilly.org/datasets/chester-cty-parcelfrontagedimensions/) | Chester County GIS | CSV, GEOJSON, SHP | 2021-05-14 |
| Real Estate / Land Records | [Philadelphia Land Bank Projects and Properties](https://opendataphilly.org/datasets/philadelphia-land-bank-projects-and-properties/) | Build Philly Now | CSV | 2026-12-16 |
| Transportation | [Active Residential Parking Permits by District](https://opendataphilly.org/datasets/active-residential-parking-permits-by-district/) | City of Philadelphia | CSV | 2026-12-13 |
| Transportation | [Chester County Bridges](https://opendataphilly.org/datasets/chester-cty-bridges/) | Chester County GIS | CSV, GEOJSON, SHP | 2019-09-04 |
| Transportation | [Chester County Railroad Lines](https://opendataphilly.org/datasets/chester-cty-railroad-lines/) | Chester County GIS | CSV, GEOJSON, SHP | 2019-01-09 |
| Transportation | [PA At-Grade Intersections](https://opendataphilly.org/datasets/pa-dot-at-grade-intersections/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA Bridges](https://opendataphilly.org/datasets/pa-dot-bridges/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA Interstate Mile Markers](https://opendataphilly.org/datasets/pa-dot-interstate-mile-markers/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA Local Roads](https://opendataphilly.org/datasets/pa-dot-local-roads/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA Municipality Boundaries](https://opendataphilly.org/datasets/pa-dot-municipality-boundaries/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA Rail Lines](https://opendataphilly.org/datasets/pa-dot-rail-lines/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA Railroad Crossings](https://opendataphilly.org/datasets/pa-dot-railroad-crossings/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA State Roads](https://opendataphilly.org/datasets/pa-dot-state-roads/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA Traffic Counts](https://opendataphilly.org/datasets/pa-dot-traffic-counts/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PA Transportation Improvement Projects](https://opendataphilly.org/datasets/pa-dot-transportation-improvement-projects/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Transportation | [PATCO GTFS](https://opendataphilly.org/datasets/patco-gtfs/) | Port Authority Transit Corporation (PATCO) | GTFS | 2026-12-12 |
| Transportation | [Philadelphia Crash Points](https://opendataphilly.org/datasets/philadelphia-crash-points/) | Azavea | CSV, GEOJSON | 2026-12-13 |
| Transportation | [SEPTA Alerts](https://opendataphilly.org/datasets/septa-alerts/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA Bus Detours](https://opendataphilly.org/datasets/septa-bus-detours/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA Elevator Outages](https://opendataphilly.org/datasets/septa-elevator-outages/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA Finances](https://opendataphilly.org/datasets/septa-finances/) | SEPTA | CSV | 2026-12-13 |
| Transportation | [SEPTA GTFS](https://opendataphilly.org/datasets/septa-gtfs/) | SEPTA | GTFS | 2026-12-13 |
| Transportation | [SEPTA Metro APIs](https://opendataphilly.org/datasets/septa-metro-apis/) | SEPTA | JSON, KML | R/PT1M |
| Transportation | [SEPTA Regional Rail APIs](https://opendataphilly.org/datasets/septa-regional-rail-trainview/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA TransitView](https://opendataphilly.org/datasets/septa-transitview/) | SEPTA | JSON | 2026-12-13 |

## Route: raster

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Environment | [Delaware River Basin High-Resolution Land Cover](https://opendataphilly.org/datasets/delaware-river-basin-high-resolution-land-cover/) | University of Vermont Spatial Analysis Lab | TIFF | 2026-12-13 |

## Route: none

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Arts / Culture / History | [Flickr (Phila. only)](https://opendataphilly.org/datasets/flickr-phila-only/) | Flickr | API, HTML, RSS |  |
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
| Economy | [Census ACS 5-Year Estimates - Philadelphia](https://opendataphilly.org/datasets/census-acs-philadelphia/) | U.S. Census Bureau | API, HTML, PDF | 2026-12-13 |
| Economy | [Philadelphia Business Dashboard](https://opendataphilly.org/datasets/philadelphia-business-dashboard/) | Pew Philadelphia Research and Policy Initiative | HTML, PDF | 2026-12-13 |
| Education | [Free Library of Philadelphia RSS Feeds](https://opendataphilly.org/datasets/free-library-of-philadelphia-rss-feeds/) | Free Library of Philadelphia | RSS | 2026-12-13 |
| Education | [GreatSchools (Phila. only)](https://opendataphilly.org/datasets/greatschools-phila-only/) | GreatSchools.org | API, HTML | 2026-12-13 |
| Education | [School District School Finder](https://opendataphilly.org/datasets/sdp-school-finder/) | School District of Philadelphia | HTML | 2026-05-03 |
| Elections / Politics | [Candidates for Elected Office](https://opendataphilly.org/datasets/candidates-for-elected-office/) | City of Philadelphia | HTML | 2026-12-13 |
| Elections / Politics | [Elected Committee People](https://opendataphilly.org/datasets/elected-committee-people/) | City of Philadelphia | HTML | 2026-12-13 |
| Elections / Politics | [Philadelphia Lobbying Information System (App)](https://opendataphilly.org/datasets/philadelphia-lobbying-information-system-app/) | City of Philadelphia | HTML | 2026-12-13 |
| Environment | [Indego Bike Share Stations](https://opendataphilly.org/datasets/indego-bike-share-stations/) | City of Philadelphia | HTML | 2026-12-13 |
| Environment | [Indego Bike Share Trips](https://opendataphilly.org/datasets/indego-bike-share-trips/) | City of Philadelphia | HTML | 2026-12-13 |
| Environment | [NOWData - NOAA Online Weather Data](https://opendataphilly.org/datasets/nowdata-noaa-online-weather-data/) | NOAA | HTML | 2026-12-13 |
| Environment | [Pennsylvania Statewide High-Resolution Tree Canopy](https://opendataphilly.org/datasets/pa-high-resolution-tree-canopy/) | University of Vermont Spatial Analysis Lab | HTML, IMG | 2026-12-13 |
| Environment | [Walk Score (Phila. only)](https://opendataphilly.org/datasets/walk-score-phila-only/) | Walk Score | API, HTML | 2026-12-13 |
| Environment | [Water Service Lines](https://opendataphilly.org/datasets/pwd-water-service-lines-app/) | City of Philadelphia | HTML | 2026-04-03 |
| Food | [FooBooz Reviews](https://opendataphilly.org/datasets/foobooz-reviews/) | Foobooz | RSS | 2026-12-13 |
| Health / Human Services | [Breathe Philly](https://opendataphilly.org/datasets/dph-breathe-philly/) | City of Philadelphia | HTML | 2026-12-13 |
| Health / Human Services | [Child Care Search](https://opendataphilly.org/datasets/pa-child-care-search/) | PA Department of Human Services | HTML | 2026-12-12 |
| Health / Human Services | [Childcare Map](https://opendataphilly.org/datasets/reinvestment-fund-childcare-map/) | Reinvestment Fund | HTML | 2026-12-13 |
| Health / Human Services | [PHA Housing Sites](https://opendataphilly.org/datasets/pha-housing-sites/) | Philadelphia Housing Authority | HTML | 2026-12-13 |
| Parks / Recreation | [DVRPC's Equity Through Access Map Toolkit](https://opendataphilly.org/datasets/dvrpc-equity-through-access-map-toolkit/) | Delaware Valley Regional Planning Commission (DVRPC) | HTML | 2026-12-13 |
| Planning / Zoning | [Build Philly Now](https://opendataphilly.org/datasets/build-philly-now/) | Build Philly Now | HTML | 2026-12-16 |
| Public Safety | [District Attorney Data Dashboard](https://opendataphilly.org/datasets/district-attorney-dashboard/) | City of Philadelphia | HTML | 2026-12-13 |
| Public Safety | [District Attorney Data Download](https://opendataphilly.org/datasets/district-attorney/) | City of Philadelphia | CSV, JSON | 2026-12-13 |
| Public Safety | [Parking Jawn](https://opendataphilly.org/datasets/nhand-parking-jawn/) | Volunteer | HTML | 2026-08-07 |
| Public Safety | [Philadelphia Gun Violence Dashboard](https://opendataphilly.org/datasets/nhand-philadelphia-gun-violence-dashboard/) | Volunteer | HTML | 2026-08-07 |
| Public Safety | [Philadelphia Public Safety Guide](https://opendataphilly.org/datasets/ppdonline-public-safety-guide/) | Volunteer | APPLICATION | 2026-12-09 |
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
| Transportation | [StreetSmartPHL](https://opendataphilly.org/datasets/street-smart-phl/) | City of Philadelphia | HTML | 2026-12-13 |
