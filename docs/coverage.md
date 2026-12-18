# OpenDataPhilly coverage

`tools/coverage.py` writes this file. It compares every dataset record in
[opendataphilly-jkan](https://github.com/opendataphilly/opendataphilly-jkan)
with `tools/sources.json`. Run it again to update it.

Each dataset has one route, the first that applies:

| Route | Meaning | Work to add it |
|---|---|---|
| mirrored | Its page, ArcGIS service or Carto table is in `sources.json` | None |
| arcgis | A resource is an ArcGIS FeatureServer or MapServer layer, or an ArcGIS Hub download of one | A spec for `new_collection.py`. A Hub item on another organisation's Hub also needs its `org_url` |
| carto | A resource is a `phl.carto.com` query | A spec for `new_collection.py` |
| file | A resource is a CSV, shapefile, GeoJSON, spreadsheet or other file | A new extractor |
| raster | A resource is imagery, a raster or a point cloud, by its format or its name | A COG or COPC pipeline |
| none | Only web pages, PDFs, feeds or live APIs | Nothing to mirror |

A dataset that `OVERRIDE` in `tools/coverage.py` names takes the route given there.
The Source column then gives the reason. A dataset that `ALSO` names holds two kinds
of data. It is listed under both routes, but the counts below count it once, under its
own route. A dataset is counted under its first category.

| Category | Datasets | mirrored | arcgis | carto | file | raster | none |
|---|---|---|---|---|---|---|---|
| Arts / Culture / History | 19 | 2 | 0 | 3 | 1 | 0 | 13 |
| Boundaries | 36 | 21 | 14 | 0 | 0 | 0 | 1 |
| Budget / Finance | 13 | 3 | 0 | 7 | 3 | 0 | 0 |
| Economy | 58 | 46 | 1 | 6 | 3 | 0 | 2 |
| Education | 24 | 3 | 1 | 2 | 15 | 0 | 3 |
| Elections / Politics | 16 | 4 | 0 | 2 | 7 | 0 | 3 |
| Environment | 76 | 26 | 23 | 9 | 11 | 2 | 5 |
| Food | 3 | 2 | 0 | 0 | 0 | 0 | 1 |
| Health / Human Services | 55 | 32 | 3 | 2 | 14 | 0 | 4 |
| Parks / Recreation | 13 | 7 | 3 | 0 | 1 | 1 | 1 |
| Planning / Zoning | 35 | 23 | 3 | 6 | 2 | 0 | 1 |
| Public Safety | 45 | 19 | 16 | 3 | 2 | 0 | 5 |
| Real Estate / Land Records | 13 | 3 | 2 | 1 | 1 | 0 | 6 |
| Transportation | 61 | 20 | 2 | 4 | 21 | 0 | 14 |
| **All** | **467** | **211** | **68** | **45** | **81** | **3** | **59** |

## Route: arcgis

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Boundaries | [Chester County Building Footprints 2015](https://opendataphilly.org/datasets/chester-cty-buildingfootprints2015/) | Chester County GIS | Hub item feddb705ee2b4a848ad76a2ae8ab7a81_0 | 2026-12-17 |
| Boundaries | [Chester County County Boundary](https://opendataphilly.org/datasets/chester-cty-county-boundary/) | Chester County GIS | Hub item ffb0339350ad4a19a10d7e8b6efd5c68_0 | 2026-12-17 |
| Boundaries | [Chester County District Court Locations](https://opendataphilly.org/datasets/chester-cty-district-court-locations/) | Chester County GIS | Hub item 632b39f3682f471ba864e6f6a382c2d0_0 | 2026-12-17 |
| Boundaries | [Chester County Magisterial Districts as of Dec. 1, 2022](https://opendataphilly.org/datasets/chester-cty-magisterial-districts-as-of-dec-1-2022/) | Chester County GIS | Hub item 632b39f3682f471ba864e6f6a382c2d0_2 | 2026-12-17 |
| Boundaries | [Chester County Municipal Boundary](https://opendataphilly.org/datasets/chester-cty-municipal-boundary/) | Chester County GIS | Hub item 47617fcb74a14a6c8844a920fe81491c_0 | 2026-12-17 |
| Boundaries | [Chester County Municipalities](https://opendataphilly.org/datasets/chester-cty-chester-county-municipalities/) | Chester County GIS | Hub item be0c841def474edc8b0ed4a1a688ad4f_0 | 2026-12-17 |
| Boundaries | [Chester County Parcels](https://opendataphilly.org/datasets/chester-cty-parcels/) | Chester County GIS | Hub item 743f6f125f1e41589c0c9841d65a0ade_0 | 2026-12-17 |
| Boundaries | [Chester County Site Address Points](https://opendataphilly.org/datasets/chester-cty-site-address-points/) | Chester County GIS | Hub item 37aa8563d1fb415db286f06198b0140d_0 | 2026-12-17 |
| Boundaries | [Chester County State House Districts](https://opendataphilly.org/datasets/chester-cty-state-house-districts/) | Chester County GIS | Hub item 27e6abbc8e7d4c249da815c477393e39_0 | 2026-12-17 |
| Boundaries | [Chester County State Senate Districts](https://opendataphilly.org/datasets/chester-cty-state-senate-districts/) | Chester County GIS | Hub item 27effbf3c74846d1a10caf19ef086b8b_0 | 2026-12-17 |
| Boundaries | [Chester County US Congressional Districts](https://opendataphilly.org/datasets/chester-cty-us-congressional-districts/) | Chester County GIS | Hub item 385e151292ce4821b65bd16e55063ccc_0 | 2026-12-17 |
| Boundaries | [Chester County Zip Codes](https://opendataphilly.org/datasets/chester-cty-zipcodes/) | Chester County GIS | Hub item 98861f4883634b28a2dbe95e41f6deaf_0 | 2026-12-17 |
| Boundaries | [Green Stormwater Infrastructure (GSI) Planning Parcels](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-gsi-planning-parcels/) | City of Philadelphia | GSI_Planning_Parcels | 2026-12-13 |
| Boundaries | [Parks & Recreation Districts](https://opendataphilly.org/datasets/parks-recreation-districts/) | City of Philadelphia | PPR_Districts_2011, PPR_Districts_2018 | 2026-12-13 |
| Economy | [Health of the City, Philadelphia Department of Public Health](https://opendataphilly.org/datasets/health-of-the-city/) | City of Philadelphia | health_of_the_city | 2026-12-13 |
| Education | [Philadelphia Universities and Colleges](https://opendataphilly.org/datasets/philadelphia-universities-and-colleges/) | City of Philadelphia | Universities_Colleges | 2026-12-13 |
| Environment | [311 Abandoned Vehicles by Hex Bins](https://opendataphilly.org/datasets/311-abandoned-vehicles-by-hex-bin/) | City of Philadelphia | hex_abandoned_vehicles | 2026-12-13 |
| Environment | [Aerial Photography (imagery)](https://opendataphilly.org/datasets/aerial-photography/) | City of Philadelphia | CityImagery_1996_6in, CityImagery_2000_18in, CityImagery_2004_6in, CityImagery_2005_16in, CityImagery_2008_3in, CityImagery_2009_6in, CityImagery_2010_3in, CityImagery_2011_12in_LEAFON, CityImagery_2012_3in, CityImagery_2014_6in, CityImagery_2015_3in, CityImagery_2016_3in, CityImagery_2017_3in, CityImagery_2018_3in, CityImagery_2019_3in, CityImagery_2020_3in, CityImagery_2022_2in, CityImagery_2023, HistoricBromleyAtlas_1895, HistoricBromleyAtlas_1910, HistoricGMHopkinsAtlas_1875, HistoricHexamerLocherAtlas_1860, HistoricLandUse_1942, HistoricLandUse_1962, Tile_Index_1996, Tile_Index_2000, Tile_Index_2004, Tile_Index_2005, Tile_Index_2008, Tile_Index_2010, Tile_Index_2011, Tile_Index_2012, Tile_Index_2014, Tile_Index_2015, Tile_Index_2016_3in, Tile_Index_2017_3in, Tile_Index_2018, Tile_Index_2019, Tile_Index_2020, Tile_index_2009 | 2026-12-17 |
| Environment | [ARCHIVED: 2007-2015 Litter Index](https://opendataphilly.org/datasets/archived-2007-2015-litter-index/) | City of Philadelphia | Litter_Index, Litter_Index_before_2015 | 2026-12-13 |
| Environment | [Chester County FEMA 100 Year Flood Zones](https://opendataphilly.org/datasets/chester-cty-fema-100-year-flood-zones/) | Chester County GIS | Hub item 053eb2545cff4487b515602cb6b289cf_0 | 2026-12-17 |
| Environment | [FEMA Flood Plain](https://opendataphilly.org/datasets/fema-flood-plain/) | City of Philadelphia | FEMA_100_Flood_Plain_2007, FEMA_100_flood_Plain, FEMA_500_Flood_Plain, FEMA_500_Flood_Plain_2007, fema_floodplain_2023 | 2026-12-13 |
| Environment | [Green Stormwater Infrastructure Planning Districts](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-planning-districts/) | City of Philadelphia | GSI_Planning_Districts | 2026-12-13 |
| Environment | [Green Stormwater Infrastructure Private Projects](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-private-projects/) | City of Philadelphia | GSI_Private_Projects_Regs, GSI_Private_Projects_Retrofit | 2026-12-13 |
| Environment | [Green Stormwater Infrastructure Public Projects](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-public-projects/) | City of Philadelphia | GSI_Public_Projects_Point, GSI_Public_Projects_Street | 2026-12-13 |
| Environment | [Large Building Energy Benchmarking Data](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/) | City of Philadelphia | Properties_Not_Reported_2018, Properties_Not_Reported_2019, Properties_Not_Reported_2020, Properties_Not_Reported_2021, Properties_Not_Reported_2022, Properties_Reported_2018, Properties_Reported_2019, Properties_Reported_2020, Properties_Reported_2021, Properties_Reported_2022, properties_not_reported_2023, properties_not_reported_2024, properties_reported_2023, properties_reported_2024 | 2026-12-17 |
| Environment | [Litter Index](https://opendataphilly.org/datasets/litter-index/) | City of Philadelphia | Litter_Index_Blocks, Litter_Index_Neighborhoods, Litter_Index_Surveys | 2026-12-13 |
| Environment | [Major Watersheds - Philadelphia](https://opendataphilly.org/datasets/pwd-major-watersheds-philadelphia/) | City of Philadelphia | Major_Watersheds_Phila | 2026-12-13 |
| Environment | [Major Watersheds - Regional](https://opendataphilly.org/datasets/pwd-major-watersheds-regional/) | City of Philadelphia | Major_Watersheds_Regional | 2026-12-17 |
| Environment | [Philadelphia Historic Maps](https://opendataphilly.org/datasets/historic-maps/) | City of Philadelphia | HistoricBromleyAtlas_1895, HistoricBromleyAtlas_1910, HistoricGMHopkinsAtlas_1875, HistoricHexamerLocherAtlas_1860, HistoricLandUse_1942, HistoricLandUse_1962 | 2026-03-24 |
| Environment | [PPR Tree Canopy](https://opendataphilly.org/datasets/ppr-tree-canopy/) | City of Philadelphia | TreeCanopyChange_2008_2018 | 2026-12-13 |
| Environment | [PWD Stormwater Billing Parcels](https://opendataphilly.org/datasets/pwd-stormwater-billing-parcels/) | City of Philadelphia | PWD_PARCELS | 2026-12-13 |
| Environment | [Rain Barrels](https://opendataphilly.org/datasets/pwd-rain-barrels/) | City of Philadelphia | RainBarrel_Installed | 2026-12-13 |
| Environment | [Rain Check Installation Sites](https://opendataphilly.org/datasets/pwd-rain-check-installation-sites/) | City of Philadelphia | RainCheck_Installed | 2026-12-13 |
| Environment | [Rain Gauges](https://opendataphilly.org/datasets/pwd-rain-gauges/) | City of Philadelphia | RAINGAUGES | 2026-12-13 |
| Environment | [Stormwater Management Practice Polygons](https://opendataphilly.org/datasets/pwd-stormwater-management-practice-polygons/) | City of Philadelphia | GSI_SMP_TYPES | 2026-12-13 |
| Environment | [Stormwater Outfalls](https://opendataphilly.org/datasets/pwd-stormwater-outfalls/) | City of Philadelphia | OUTFALLS | 2026-12-13 |
| Environment | [Topographic Change in Philadelphia](https://opendataphilly.org/datasets/topographic-change-in-philadelphia/) | US Geological Survey | USGSPhillyTopographic | 2026-12-13 |
| Environment | [Water Department Grants Disbursed](https://opendataphilly.org/datasets/pwd-water-department-grants-disbursed/) | City of Philadelphia | GSI_SoakItUp_Adoption_Sites | 2026-12-13 |
| Environment | [Watercourses Designated for Protection](https://opendataphilly.org/datasets/pwd-watercourses-designated-for-protection/) | City of Philadelphia | Zoning_Hydrology_Line_2012, Zoning_Hydrology_Poly_2012 | 2026-12-13 |
| Health / Human Services | [Philadelphia Free Food and Meal Sites](https://opendataphilly.org/datasets/free-food-and-meal-sites/) | City of Philadelphia | free_meal_sites | 2026-12-13 |
| Health / Human Services | [PPR Playstreets Locations](https://opendataphilly.org/datasets/ppr-playstreets-locations/) | City of Philadelphia | PPR_Playstreets_Locations, ppr_play_streets_centerline | 2026-12-13 |
| Health / Human Services | [Vision Zero High Injury Network](https://opendataphilly.org/datasets/vision-zero-high-injury-network/) | City of Philadelphia | high_injury_network_2025 | 2026-12-13 |
| Parks / Recreation | [Bike Network - Supporting Datasets](https://opendataphilly.org/datasets/bike-network-supporting-datasets/) | City of Philadelphia | PhiladelphiaBikeNetwork_SupportingDatasets | 2026-12-13 |
| Parks / Recreation | [Chester County Existing Surfaced Trails](https://opendataphilly.org/datasets/chester-cty-existing-surfaced-trails/) | Chester County GIS | Hub item 50a68bfab71c4ac08eafca413816a802_0 | 2026-12-17 |
| Parks / Recreation | [Chester County Municipal Recreation](https://opendataphilly.org/datasets/chester-cty-municipal-recreation/) | Chester County GIS | Hub item 60e0672bfaa34ab599cbff96bd85ffcb_0 | 2026-12-17 |
| Planning / Zoning | [2010 Urbanized Areas Around Chester County PA](https://opendataphilly.org/datasets/chester-cty-2010urbanizedareasaroundchestercountypa/) | Chester County GIS | Hub item 0e728b7df59c40d9a8160ee8cb9cbd1c_0 | 2026-12-17 |
| Planning / Zoning | [Chester County Impervious Surface 2015](https://opendataphilly.org/datasets/chester-cty-impervious-surface-2015/) | Chester County GIS | Hub item b7b360cdf009481880cdd6b23705fb5e_0 | 2026-12-17 |
| Planning / Zoning | [Chester County Proposed Land Development Plans](https://opendataphilly.org/datasets/chester-cty-proposed-land-development-plans/) | Chester County GIS | Hub item 935df7a97656451aadf235a2b62c8d12_2 | 2026-12-17 |
| Public Safety | [Chester County ALS Response Territory](https://opendataphilly.org/datasets/chester-cty-als-response-territory/) | Chester County GIS | Hub item eaa53e43cd0544d19442d57a3762b272_1 | 2026-12-17 |
| Public Safety | [Chester County Ambulance Stations](https://opendataphilly.org/datasets/chester-cty-ambulance-stations/) | Chester County GIS | Hub item b3a0ba255a7f4fce883621583eca4cdb_1 | 2026-12-17 |
| Public Safety | [Chester County BLS Response Territory](https://opendataphilly.org/datasets/chester-cty-bls-response-territory/) | Chester County GIS | Hub item eaa53e43cd0544d19442d57a3762b272_0 | 2026-12-17 |
| Public Safety | [Chester County EMS Response Territory Combined](https://opendataphilly.org/datasets/chester-cty-ems-response-territory-combined/) | Chester County GIS | Hub item eaa53e43cd0544d19442d57a3762b272_2 | 2026-12-17 |
| Public Safety | [Chester County Fire ESZ](https://opendataphilly.org/datasets/chester-cty-fire-esz/) | Chester County GIS | Hub item f8cbf11f4dde4c87bc96173596550caa_1 | 2026-12-17 |
| Public Safety | [Chester County Fire Hydrants](https://opendataphilly.org/datasets/chester-cty-fire-hydrants/) | Chester County GIS | Hub item c4844c06f3fb4d5eac75be26a7603780_0 | 2026-12-17 |
| Public Safety | [Chester County Fire Response Territory](https://opendataphilly.org/datasets/chester-cty-fire-response-territory/) | Chester County GIS | Hub item f8cbf11f4dde4c87bc96173596550caa_4 | 2026-12-17 |
| Public Safety | [Chester County Fire Stations](https://opendataphilly.org/datasets/chester-cty-fire-stations/) | Chester County GIS | Hub item 5c88d023f9af465e96be8ef2b3486ddd_1 | 2026-12-17 |
| Public Safety | [Chester County Hospitals](https://opendataphilly.org/datasets/chester-cty-hospitals/) | Chester County GIS | Hub item beb86449cb744a72a4985cb9fe85ceed_0 | 2026-12-17 |
| Public Safety | [Chester County Police Emergency Service Zones](https://opendataphilly.org/datasets/chester-cty-police-emergency-service-zones/) | Chester County GIS | Hub item 10e708d60e8a445da87b83b866cde15a_1 | 2026-12-17 |
| Public Safety | [Chester County Police Response Territory](https://opendataphilly.org/datasets/chester-cty-police-response-territory/) | Chester County GIS | Hub item 10e708d60e8a445da87b83b866cde15a_0 | 2026-12-17 |
| Public Safety | [Chester County Police Stations](https://opendataphilly.org/datasets/chester-cty-police-stations/) | Chester County GIS | Hub item b8c621b0d8b645a7be41695188d826d6_0 | 2026-12-17 |
| Public Safety | [Chester County PSAP Boundary](https://opendataphilly.org/datasets/chester-cty-psap-boundary/) | Chester County GIS | Hub item f6c2dd7c667e43388def5df805574abf_2 | 2026-12-17 |
| Public Safety | [Crashes data](https://opendataphilly.org/datasets/crashes/) | City of Philadelphia | COLLISION_CRASH_2016_2020, collision_crash_2018_2022, collision_crash_2019_2023, collision_crash_2020_2024 | 2026-12-13 |
| Public Safety | [OPS Anti Violence and Overdose Prevention Grants](https://opendataphilly.org/datasets/ops-anti-violence-and-overdose-prevention-grants/) | City of Philadelphia | ops_all_grant_awards_data, ops_grants_service_areas | 2026-12-17 |
| Public Safety | [Traffic Calming Devices by Hexbins](https://opendataphilly.org/datasets/traffic-calming-devices-by-hex-bins/) | City of Philadelphia | hex_traffic_calming | 2026-12-13 |
| Real Estate / Land Records | [Chester County Parcel Frontage Dimensions](https://opendataphilly.org/datasets/chester-cty-parcelfrontagedimensions/) | Chester County GIS | Hub item 00e4a029de36401187e4fc860c1a8414_0 | 2026-12-17 |
| Real Estate / Land Records | [Vacant Lot Cleanups](https://opendataphilly.org/datasets/vacant-lot-cleanups/) | City of Philadelphia | clip_vacant_lot_abatements | 2026-05-13 |
| Transportation | [Chester County Bridges](https://opendataphilly.org/datasets/chester-cty-bridges/) | Chester County GIS | Hub item c5ad0440c4a2404fab64c8a44abecef2_0 | 2026-12-17 |
| Transportation | [Chester County Railroad Lines](https://opendataphilly.org/datasets/chester-cty-railroad-lines/) | Chester County GIS | Hub item d43c3672eef54e0fa6fbc388ebb2a6ed_0 | 2026-12-17 |

## Route: carto

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Arts / Culture / History | [Percent for Art Locations](https://opendataphilly.org/datasets/percent-for-art-locations/) | City of Philadelphia | percent_for_art_public | 2026-12-13 |
| Arts / Culture / History | [Philadelphia Registered Historic Districts](https://opendataphilly.org/datasets/philadelphia-registered-historic-districts/) | City of Philadelphia | historicdistricts_local | 2026-12-15 |
| Arts / Culture / History | [Philadelphia Registered Historic Properties](https://opendataphilly.org/datasets/philadelphia-registered-historic-properties/) | City of Philadelphia | historic_sites_philreg | 2026-12-15 |
| Budget / Finance | [City Employee Earnings](https://opendataphilly.org/datasets/city-employee-earnings/) | City of Philadelphia | employee_earnings | 2026-12-13 |
| Budget / Finance | [City Operating Budget](https://opendataphilly.org/datasets/city-operating-budget/) | City of Philadelphia | operating_budget_fy_2015_adopted, operating_budget_fy_2015_current_estimate, operating_budget_fy_2016_adopted, operating_budget_fy_2016_proposed, operating_budget_fy_2017_proposed, operating_budget_fy_2018_proposed, operating_budget_fy_2019_proposed | 2026-12-13 |
| Budget / Finance | [City-Registered Local Businesses](https://opendataphilly.org/datasets/city-registered-local-businesses/) | City of Philadelphia | registered_local_businesses | 2026-12-17 |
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
| Budget / Finance | [Commodities Contracts](https://opendataphilly.org/datasets/commodities-contracts/) | City of Philadelphia | CSV | 2026-12-17 |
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
| Education | [School District School Progress Report Data](https://opendataphilly.org/datasets/sdp-school-progress-report-data/) | School District of Philadelphia | CSV, XLSX, ZIP | 2026-12-17 |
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
| Environment | [Digital Elevation Model (DEM)](https://opendataphilly.org/datasets/digital-elevation-model-dem/) | City of Philadelphia | GDB | 2026-12-13 |
| Environment | [Flood Hazard Zone Layer](https://opendataphilly.org/datasets/fema-flood-hazard-zone-layer/) | Federal Insurance and Mitigation Administration (FEMA) | SHP | 2026-12-12 |
| Environment | [Impervious Surfaces](https://opendataphilly.org/datasets/impervious-surfaces/) | City of Philadelphia | SHP | 2026-12-13 |
| Environment | [LiDAR-LAS data](https://opendataphilly.org/datasets/lidar-las-data/) | City of Philadelphia | GDB | 2026-12-13 |
| Environment | [Municipal Waste Operations](https://opendataphilly.org/datasets/pa-dep-municipal-waste-operations/) | PA Department of Environmental Protection | GEOJSON, SHP | 2026-12-12 |
| Environment | [PA Drain Pipes](https://opendataphilly.org/datasets/pa-dot-drain-pipes/) | PA Department of Transportation | GEOJSON, SHP | 2026-12-12 |
| Environment | [PA Soil Survey](https://opendataphilly.org/datasets/pa-nrcs-soil-survey/) | Natural Resources Conservation Service | GEOJSON, SHP | 2026-12-13 |
| Environment | [PA Tornadoes, 1950-2004](https://opendataphilly.org/datasets/pa-noaa-tornadoes-1950-2004/) | Storm Prediction Center | CSV, SHP | 2026-12-15 |
| Environment | [Riparian Buffers](https://opendataphilly.org/datasets/riparian-buffers/) | Heritage Conservancy | SHP | 2026-12-15 |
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
| Parks / Recreation | [Pennypack Park Trail Map](https://opendataphilly.org/datasets/pennypack-park-trail-map/) | Volunteer | GEOJSON, SHP | 2026-12-17 |
| Planning / Zoning | [Historic Zoning Base Maps](https://opendataphilly.org/datasets/historic-philadelphia-zoning/) | OpenDataPhilly | SHP | 2026-12-13 |
| Planning / Zoning | [Philadelphia Neighborhoods](https://opendataphilly.org/datasets/philadelphia-neighborhoods/) | OpenDataPhilly | GEOJSON, SHP | 2026-12-17 |
| Public Safety | [2020 Census to Police District Crosswalk](https://opendataphilly.org/datasets/2020-census-police-district-crosswalk/) | Villanova University | CSV | 2026-12-12 |
| Public Safety | [Philadelphia Police Complaint Archive](https://opendataphilly.org/datasets/philadelphia-police-complaint-archive/) | Philly Declaration | CSV | 2026-12-15 |
| Real Estate / Land Records | [Philadelphia Land Bank Projects and Properties](https://opendataphilly.org/datasets/philadelphia-land-bank-projects-and-properties/) | Build Philly Now | CSV | 2026-12-16 |
| Transportation | [Active Residential Parking Permits by District](https://opendataphilly.org/datasets/active-residential-parking-permits-by-district/) | City of Philadelphia | CSV | 2026-12-13 |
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
| Transportation | [SEPTA Metro APIs](https://opendataphilly.org/datasets/septa-metro-apis/) | SEPTA | JSON, KML | 2026-12-15 |
| Transportation | [SEPTA Regional Rail APIs](https://opendataphilly.org/datasets/septa-regional-rail-trainview/) | SEPTA | JSON | 2026-12-13 |
| Transportation | [SEPTA TransitView](https://opendataphilly.org/datasets/septa-transitview/) | SEPTA | JSON | 2026-12-13 |

## Route: raster

| Category | Dataset | Publisher | Source | Record updated |
|---|---|---|---|---|
| Environment | [Aerial Photography (imagery)](https://opendataphilly.org/datasets/aerial-photography/) | City of Philadelphia | aerial imagery; the Tile_Index layers are its vector index | 2026-12-17 |
| Environment | [Delaware River Basin High-Resolution Land Cover](https://opendataphilly.org/datasets/delaware-river-basin-high-resolution-land-cover/) | University of Vermont Spatial Analysis Lab | TIFF | 2026-12-17 |
| Environment | [Pennsylvania Statewide High-Resolution Tree Canopy](https://opendataphilly.org/datasets/pa-high-resolution-tree-canopy/) | University of Vermont Spatial Analysis Lab | IMG | 2026-12-17 |
| Parks / Recreation | [Philadelphia Land Cover Raster](https://opendataphilly.org/datasets/philadelphia-land-cover-raster/) | City of Philadelphia | GDB, HTML, ZIP | 2026-12-13 |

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
| Education | [School District School Finder](https://opendataphilly.org/datasets/sdp-school-finder/) | School District of Philadelphia | HTML | 2026-05-03 |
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
| Planning / Zoning | [Build Philly Now](https://opendataphilly.org/datasets/build-philly-now/) | Build Philly Now | HTML | 2026-12-16 |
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
