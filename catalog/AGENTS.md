# AGENTS.md — OpenDataPhilly in Portolan

Guidance for AI agents and LLMs working with this catalog.

**One rule survives every edit to this file.** Every claim here is either quoted
from a source or measured from the data. If you cannot point at where a fact
came from, it does not belong in this file.

## Overview

Mirrors of [OpenDataPhilly](https://opendataphilly.org/) datasets, grouped
into topic subcatalogs. The public root is
`https://data.source.coop/opendataphilly/odp-portolan/catalog.json`.
Collections are added in stages, so walk the `child` links from the root for
the current set. The collections below describe property, zoning, vacancy,
boundaries, census geography, streets, trees, landmarks, lead certification,
and tax balances.

Every collection is GeoParquet in CRS84 (longitude, latitude) with a PMTiles
rendering alongside it. The collections with `None` in the Geometry column
below are tables with no geometry and no PMTiles.

## Collections

| Collection | Path | Geometry | What it answers |
|---|---|---|---|
| `dor_parcel` | `property/dor_parcel` | Polygon | Where are the property boundaries? |
| `li_building_footprints` | `property/li_building_footprints` | Polygon | Where are the buildings, and how tall? |
| `vacant_indicators_land` | `property/vacant_indicators_land` | Polygon | Which lots look empty? |
| `vacant_indicators_bldg` | `property/vacant_indicators_bldg` | Polygon | Which buildings look empty? |
| `land_use` | `land_use_zoning/land_use` | Polygon | What is happening on this land? |
| `zoning_basedistricts` | `land_use_zoning/zoning_basedistricts` | Polygon | What does the code permit here? |
| `zoning_overlays` | `land_use_zoning/zoning_overlays` | Polygon | What extra rules apply here? |
| `zoning_descriptions` | `land_use_zoning/zoning_descriptions` | None | What does this zoning code mean? |
| `council_districts_2024` | `boundaries/council_districts_2024` | Polygon | Who represents this area? |
| `landmark_alias` | `arts_culture_history/landmark_alias` | None | What other names does a landmark have? |
| `landmark_points` | `arts_culture_history/landmark_points` | Point | Where are the named landmarks? |
| `landmark_poly` | `arts_culture_history/landmark_poly` | Polygon | What area does a landmark cover? |
| `census_block_groups_1990` | `boundaries/census_block_groups_1990` | Polygon | Census block group geography for the 1990 census |
| `census_block_groups_2000` | `boundaries/census_block_groups_2000` | Polygon | Census block group geography for the 2000 census |
| `census_block_groups_2010` | `boundaries/census_block_groups_2010` | Polygon | Census block group geography for the 2010 census |
| `census_blocks_2000` | `boundaries/census_blocks_2000` | Polygon | Census block geography for the 2000 census |
| `census_blocks_2010` | `boundaries/census_blocks_2010` | Polygon | Census block geography for the 2010 census |
| `census_tracts_1990` | `boundaries/census_tracts_1990` | Polygon | Census tract geography for the 1990 census |
| `census_tracts_2000` | `boundaries/census_tracts_2000` | Polygon | Census tract geography for the 2000 census |
| `census_tracts_2010` | `boundaries/census_tracts_2010` | Polygon | Census tract geography for the 2010 census |
| `city_limits` | `boundaries/city_limits` | Polygon | Where is the city boundary? |
| `council_districts_1990` | `boundaries/council_districts_1990` | Polygon | Who represented this area from 1990? |
| `council_districts_2000` | `boundaries/council_districts_2000` | Polygon | Who represented this area from 2000? |
| `council_districts_2016` | `boundaries/council_districts_2016` | Polygon | Who represented this area from 2016? |
| `political_divisions` | `boundaries/political_divisions` | Polygon | Which ward division (precinct) is this? |
| `political_wards` | `boundaries/political_wards` | Polygon | Which ward is this? |
| `historic_streams_arc` | `environment/historic_streams_arc` | Line | Where did the historic streams run? |
| `historic_streams_poly` | `environment/historic_streams_poly` | Polygon | Where were the historic stream areas? |
| `ppr_tree_inventory` | `environment/ppr_tree_inventory` | Point | Where are the trees? |
| `lhhp_lead_certifications` | `health_human_services/lhhp_lead_certifications` | None | Is this rental property certified lead safe? |
| `real_estate_tax_balances_census_tract` | `property/real_estate_tax_balances_census_tract` | None | How much real estate tax is owed per tract? |
| `real_estate_tax_balances_council_district` | `property/real_estate_tax_balances_council_district` | None | How much real estate tax is owed per council district? |
| `real_estate_tax_balances_zip_code` | `property/real_estate_tax_balances_zip_code` | None | How much real estate tax is owed per ZIP code? |
| `bike_network` | `transportation/bike_network` | Line | Where are the bike lanes? |
| `street_centerline` | `transportation/street_centerline` | Line | Where are the streets, and what are they called? |
| `septa_transit_stops` | `transportation/septa_transit_stops` | Point | Where does SEPTA stop, and which routes serve each stop? |
| `septa_transit_routes` | `transportation/septa_transit_routes` | Line | Where does each SEPTA route run? |
| `septa_regional_rail_stations` | `transportation/septa_regional_rail_stations` | Point | Where are the Regional Rail stations? |
| `septa_regional_rail_lines` | `transportation/septa_regional_rail_lines` | Line | Where do the Regional Rail lines run? |
| `septa_trolley_stations` | `transportation/septa_trolley_stations` | Point | Where are the trolley stations? |
| `septa_trolley_lines` | `transportation/septa_trolley_lines` | Line | Where do the trolley lines run? |
| `septa_highspeed_stations` | `transportation/septa_highspeed_stations` | Point | Where are the subway and elevated stations? |
| `septa_highspeed_lines` | `transportation/septa_highspeed_lines` | Line | Where do the subway and elevated lines run? |
| `septa_regional_rail_station_summary` | `transportation/septa_regional_rail_station_summary` | Point | How many riders board and leave each Regional Rail station, by year? |
| `septa_ridership_by_mode` | `transportation/septa_ridership_by_mode` | None | How many weekday trips does each mode carry per month? |
| `septa_ridership_by_route` | `transportation/septa_ridership_by_route` | None | How many weekday trips does each bus or trolley route carry per month? |
| `shooting_victims` | `public_safety/shooting_victims` | Point | Where and when were people shot? |
| `ppd_complaints` | `public_safety/ppd_complaints` | None | Which civilian complaints against police were filed, and what did they allege? |
| `ppd_complaint_disciplines` | `public_safety/ppd_complaint_disciplines` | None | What did Internal Affairs find for each allegation, and about which officer? |
| `ppd_complainant_demographics` | `public_safety/ppd_complainant_demographics` | None | What is the race, sex and age of each complainant? |
| `ppd_complaints_history` | `public_safety/ppd_complaints_history` | None | When was each complaint released, investigated and closed? |
| `li_unsafe` | `public_safety/li_unsafe` | Point | Which buildings did L&I cite as unsafe? |
| `li_imm_dang` | `public_safety/li_imm_dang` | Point | Which buildings did L&I cite as imminently dangerous? |
| `li_demolitions` | `economy/li_demolitions` | Point | Where were buildings demolished, by whom, and when? |
| `li_business_licenses` | `economy/li_business_licenses` | Point | Which businesses hold which licenses, at which property? |
| `polling_places` | `elections_politics/polling_places` | Point | Where does each division vote? |
| `opa_properties_public` | `property/opa_properties_public` | Point | What are each property's characteristics, owner and assessed value? |
| `service_requests_311` | `environment/service_requests_311` | Point | What did residents ask the City to fix, where, and how fast was it closed? |
| `crime_incidents` | `public_safety/crime_incidents` | Point | Where and when did the police record each kind of crime? |
| `real_estate_transfers` | `economy/real_estate_transfers` | Point | Which properties changed hands or were mortgaged, when, and for how much? |
| `li_violations` | `public_safety/li_violations` | Point | Which properties received code violations, for what, and were they resolved? |
| `li_permits` | `land_use_zoning/li_permits` | Point | Where did L&I permit construction, demolition, or a change of use, and when? |
| `election_results` | `elections_politics/election_results` | None | How many votes did each candidate get in each division? |
| `nac_offices` | `health_human_services/nac_offices` | Point | Where are the Neighborhood Advisory Committee offices? |
| `ccd_police` | `public_safety/ccd_police` | Polygon | What area does the Center City District police patrol? |
| `ccd_boundary` | `boundaries/ccd_boundary` | Polygon | What area does the Center City District cover? |
| `city_plan_boundary` | `land_use_zoning/city_plan_boundary` | Polygon | Where are the City Plan boundaries? |
| `leaf_collection_areas` | `environment/leaf_collection_areas` | Polygon | Which leaf collection area holds an address? |
| `leaf_collection_areas_arc` | `environment/leaf_collection_areas_arc` | Line | Where are the leaf collection area edges? |
| `li_districts_broad` | `boundaries/li_districts_broad` | Polygon | Which L&I district office covers an address? |
| `li_districts` | `boundaries/li_districts` | Polygon | Which L&I district covers an address? |
| `ppr_ops_districts` | `boundaries/ppr_ops_districts` | Polygon | Which PPR operations district covers an area? |
| `ppr_parktree_districts` | `boundaries/ppr_parktree_districts` | Polygon | Which PPR park tree district covers an area? |
| `h3_hex_grid_r7` | `boundaries/h3_hex_grid_r7` | Polygon | Which H3 resolution 7 cell holds a point? |
| `h3_hex_grid_r8` | `boundaries/h3_hex_grid_r8` | Polygon | Which H3 resolution 8 cell holds a point? |
| `h3_hex_grid_r9` | `boundaries/h3_hex_grid_r9` | Polygon | Which H3 resolution 9 cell holds a point? |
| `h3_hex_grid_r10` | `boundaries/h3_hex_grid_r10` | Polygon | Which H3 resolution 10 cell holds a point? |
| `phillyrising_boundaries` | `boundaries/phillyrising_boundaries` | Polygon | Where were the PhillyRising program areas? |
| `police_service_areas` | `boundaries/police_service_areas` | Polygon | Which Police Service Area covers an address? |
| `ppr_prog_districts` | `boundaries/ppr_prog_districts` | Polygon | Which PPR program district covers an area? |
| `ppr_prog_districts_2023` | `boundaries/ppr_prog_districts_2023` | Polygon | Which 2023 PPR program district covers an area? |
| `ppr_streettree_districts` | `boundaries/ppr_streettree_districts` | Polygon | Which PPR street tree district covers an area? |
| `sanitation_districts` | `boundaries/sanitation_districts` | Polygon | Which sanitation district covers an address? |
| `sanitation_districts_arc` | `boundaries/sanitation_districts_arc` | Line | Where are the sanitation district edges? |
| `vending_special_districts` | `economy/vending_special_districts` | Polygon | Where do special sidewalk vending rules apply? |
| `vending_regulations` | `economy/vending_regulations` | Polygon | Which vending rules apply on a block? |
| `zip_codes` | `boundaries/zip_codes` | Polygon | Which Zip Code holds an address? |
| `zip_codes_arc` | `boundaries/zip_codes_arc` | Line | Where are the Zip Code edges? |
| `city_facilities` | `property/city_facilities` | Point | Which buildings does the City own, lease or operate? |
| `housing_counseling_agencies` | `health_human_services/housing_counseling_agencies` | Point | Where are the City-funded housing counseling agencies? |
| `affordable_housing_production` | `property/affordable_housing_production` | Point | Where did DHCD fund affordable housing? |
| `ams_latest_readings` | `environment/ams_latest_readings` | Point | What did each air quality sensor read last? |
| `food_access_lna` | `health_human_services/food_access_lna` | Polygon | Which areas had low access to healthy food? |
| `walkable_access_healthy_food` | `health_human_services/walkable_access_healthy_food` | Polygon | Which blocks had walkable access to healthy food? |
| `boost_your_business` | `economy/boost_your_business` | Point | Where are the Boost Your Business grantees? |
| `business_improvement_districts` | `economy/business_improvement_districts` | Polygon | Which Business Improvement District covers an address? |
| `catalyst_fund` | `economy/catalyst_fund` | Point | Where are the Catalyst Fund grantees? |
| `li_rental_suitability` | `property/li_rental_suitability` | None | Which properties were certified as suitable to rent? |
| `hex_commerce_grants` | `economy/hex_commerce_grants` | Polygon | How many Commerce grants fall in each hex? |
| `commercial_corridors` | `economy/commercial_corridors` | Polygon | Where are the commercial corridors? |
| `covid19_testing_sites` | `health_human_services/covid19_testing_sites` | Point | Where were the COVID-19 test sites? |
| `creal_loans` | `economy/creal_loans` | Point | Where are the CREAL loan recipients? |
| `empowerment_zones` | `economy/empowerment_zones` | Polygon | Where are the Empowerment Zones? |
| `instore_program` | `economy/instore_program` | Point | Where are the InStore loan projects? |
| `li_enforcement_actions` | `public_safety/li_enforcement_actions` | None | What enforcement actions did L&I take? |
| `language_services_usage` | `economy/language_services_usage` | None | How do City departments use translation and interpretation? |
| `li_building_cert_summary` | `property/li_building_cert_summary` | None | Which buildings are due for a periodic certification? |
| `li_building_certs` | `property/li_building_certs` | None | Which building certifications were filed? |
| `li_dumpsters` | `economy/li_dumpsters` | None | Which dumpsters does a licensed business service? |
| `li_ease_of_business` | `economy/li_ease_of_business` | None | How long do L&I plan reviews take? |
| `li_permit_documents` | `land_use_zoning/li_permit_documents` | Point | Where are the certificates of occupancy, variances and denials? |
| `li_bee_investigations` | `economy/li_bee_investigations` | Point | Where did the BEE program investigate? |
| `phillystat360_metrics` | `economy/phillystat360_metrics` | None | Which measures does the Philly Stat 360 dashboard show? |
| `neighborhood_food_retail` | `health_human_services/neighborhood_food_retail` | Polygon | How does food retail access vary by block group? |
| `neighborhood_funding_stream` | `economy/neighborhood_funding_stream` | Point | Where are the Neighborhood Funding Stream grantees? |
| `no_thru_trucks` | `transportation/no_thru_trucks` | Line | Which streets have no through trucks? |
| `pbln_incentive_grants` | `economy/pbln_incentive_grants` | Point | Where are the PBLN incentive grantees? |
| `household_internet_survey_2021` | `economy/household_internet_survey_2021` | None | What did households report about home internet in 2021? |
| `phl_made_grants` | `economy/phl_made_grants` | Point | Where are the PHL Made grantees? |
| `piers` | `property/piers` | Polygon | Which waterway structures may need a pier certification? |
| `quality_jobs_program` | `economy/quality_jobs_program` | Point | Where are the Quality Jobs Program grantees? |
| `redevelopment_certified_areas` | `land_use_zoning/redevelopment_certified_areas` | Polygon | Which areas are certified for redevelopment? |
| `storefront_improvement` | `economy/storefront_improvement` | Point | Where did the Storefront Improvement Program pay grants? |
| `hex_storefront_improvement` | `economy/hex_storefront_improvement` | Polygon | How many storefront grants fall in each hex? |
| `street_nodes` | `transportation/street_nodes` | Point | Where do street centerlines meet? |
| `street_place_names` | `transportation/street_place_names` | None | Which address goes with a named place? |
| `street_poles` | `transportation/street_poles` | Point | Where are the City's street poles? |
| `tcb_clean_corridors` | `economy/tcb_clean_corridors` | Line | Which corridors does the TCB program clean? |
| `tcb_trees` | `environment/tcb_trees` | Point | Where did the TCB program plant trees? |
| `tmf_emergency_grants` | `economy/tmf_emergency_grants` | Point | Where are the TMF emergency grantees? |
| `tobacco_retailer_permits` | `health_human_services/tobacco_retailer_permits` | Point | Where are the permitted tobacco retailers? |
| `vending_prohibited_streets` | `economy/vending_prohibited_streets` | Line | On which streets is vending prohibited? |
| `vending_prohibition_exceptions` | `economy/vending_prohibition_exceptions` | Line | Where are the exceptions to the vending prohibitions? |
| `west_philadelphia_promise_zone` | `boundaries/west_philadelphia_promise_zone` | Polygon | What area does the West Philadelphia Promise Zone cover? |
| `zero_fare_trips_hex` | `transportation/zero_fare_trips_hex` | Polygon | Where do Zero Fare participants ride? |
| `schools` | `property/schools` | Point | Where are the schools? |
| `schools_parcels` | `property/schools_parcels` | Polygon | Which parcels do schools occupy? |
| `tobacco_free_school_zones` | `health_human_services/tobacco_free_school_zones` | Polygon | Where are the tobacco-free school zones? |
| `parcels_in_tobacco_free_zones` | `health_human_services/parcels_in_tobacco_free_zones` | Polygon | Which parcels lie in a tobacco-free school zone? |
| `election_turnout_city` | `elections_politics/election_turnout_city` | None | What was citywide turnout in each election? |
| `election_turnout_ward` | `elections_politics/election_turnout_ward` | None | What was turnout in each ward? |
| `election_turnout_ward_rank_5` | `elections_politics/election_turnout_ward_rank_5` | None | Which wards had the highest and lowest turnout? |
| `election_turnout_division` | `elections_politics/election_turnout_division` | None | What was turnout in each division? |
| `big_belly_baskets` | `environment/big_belly_baskets` | Point | Where are the Big Belly waste baskets? |
| `citywide_cleaning_tasks` | `environment/citywide_cleaning_tasks` | Point | Where did the Citywide Cleaning Program work? |
| `hex_water_inlets_cleaned` | `environment/hex_water_inlets_cleaned` | Polygon | How many inlets did PWD clean in each hex? |
| `combined_sewer_service_area` | `environment/combined_sewer_service_area` | Polygon | Which part of the city has combined sewers? |
| `community_compost_sites` | `environment/community_compost_sites` | Point | Where are the community compost sites? |
| `dams` | `environment/dams` | Point | Where are the dams? |
| `hydrographic_features_arc` | `environment/hydrographic_features_arc` | Line | Where are the streams and shorelines? |
| `hydrographic_features_poly` | `environment/hydrographic_features_poly` | Polygon | Where are the rivers, ponds and reservoirs? |
| `phs_landcare` | `environment/phs_landcare` | Polygon | Which vacant lots does LandCare maintain? |
| `leaf_dropoff_sites` | `environment/leaf_dropoff_sites` | Point | Where can residents drop off bagged leaves? |
| `ppr_program_sites` | `environment/ppr_program_sites` | Point | Where are the PPR program sites? |
| `ppr_trails` | `environment/ppr_trails` | Line | Where are the PPR trails? |
| `ppr_friends_groups` | `environment/ppr_friends_groups` | Point | Where are the PPR friends groups? |
| `ppr_swimming_pools` | `environment/ppr_swimming_pools` | Point | Where are the PPR swimming pools? |
| `pwd_geotechnical_tests` | `environment/pwd_geotechnical_tests` | Point | Where did PWD test soil for stormwater infrastructure? |
| `pwd_sewersheds` | `environment/pwd_sewersheds` | Polygon | Which sewershed drains an area? |
| `pwd_stream_sampling_locations` | `environment/pwd_stream_sampling_locations` | Point | Where does PWD sample streams? |
| `recycling_diversion_rate` | `environment/recycling_diversion_rate` | Polygon | What share of waste is recycled in each area? |
| `registered_community_gardens` | `environment/registered_community_gardens` | Point | Where are the registered community gardens? |
| `sanitation_areas` | `boundaries/sanitation_areas` | Polygon | Which sanitation area covers an address? |
| `collection_day_boundaries` | `environment/collection_day_boundaries` | Polygon | Which day is trash collected at an address? |
| `collection_day_boundaries_arc` | `environment/collection_day_boundaries_arc` | Line | Where are the collection day area edges? |
| `sanitation_convenience_centers` | `environment/sanitation_convenience_centers` | Point | Where are the sanitation convenience centers? |
| `ppr_urban_agriculture_projects` | `environment/ppr_urban_agriculture_projects` | Point | Where are the urban agriculture projects? |
| `wire_baskets` | `environment/wire_baskets` | Point | Where are the wire waste baskets? |
| `farmers_markets` | `health_human_services/farmers_markets` | Point | Where are the farmers' markets? |
| `wic_offices` | `health_human_services/wic_offices` | Point | Where are the WIC offices? |
| `air_monitoring_stations` | `environment/air_monitoring_stations` | Point | Where are the air monitoring stations? |
| `healthy_chinese_takeout` | `health_human_services/healthy_chinese_takeout` | Point | Which takeout restaurants joined the Healthy Chinese Takeout program? |
| `lactation_spaces` | `health_human_services/lactation_spaces` | Point | Where are the City's public lactation spaces? |
| `hex_community_engagement` | `health_human_services/hex_community_engagement` | Polygon | How much community engagement happened in each hex? |
| `condom_distribution_sites` | `health_human_services/condom_distribution_sites` | Point | Where are the condom distribution sites? |
| `covid_deaths_by_week` | `health_human_services/covid_deaths_by_week` | None | How many COVID deaths did the City report each week? |
| `covid_hospitalizations_by_week` | `health_human_services/covid_hospitalizations_by_week` | None | How many COVID hospitalizations did the City report each week? |
| `flu_shot_clinics` | `health_human_services/flu_shot_clinics` | Point | Where and when are the flu shot clinics? |
| `free_wifi_locations` | `economy/free_wifi_locations` | Point | Where is free City Wi-Fi? |
| `health_centers` | `health_human_services/health_centers` | Point | Where are the health centers? |
| `healthy_start_crcs` | `health_human_services/healthy_start_crcs` | Point | Where are the Healthy Start resource centers? |
| `heat_vulnerability_ct` | `health_human_services/heat_vulnerability_ct` | Polygon | Which census tracts are most vulnerable to heat? |
| `hiv_testing_sites` | `health_human_services/hiv_testing_sites` | Point | Where are the HIV testing sites? |
| `hex_kensington_commerce_grants` | `economy/hex_kensington_commerce_grants` | Polygon | How many Kensington Commerce grants fall in each hex? |
| `mini_city_halls` | `health_human_services/mini_city_halls` | Point | Where are the Mini City Halls? |
| `narcan_administrations_zip` | `health_human_services/narcan_administrations_zip` | None | How many Narcan administrations happened in each ZIP code? |
| `narcotics_hex_centroids` | `public_safety/narcotics_hex_centroids` | Point | Where is narcotics activity reported, by hex? |
| `neighborhood_resources` | `health_human_services/neighborhood_resources` | Point | Where are the neighborhood resource sites? |
| `ocf_assets_kensington` | `health_human_services/ocf_assets_kensington` | Point | Which community assets does OCF list in Kensington? |
| `ohs_pit_zones` | `health_human_services/ohs_pit_zones` | Polygon | Which zones does the Point-in-Time count use? |
| `overdose_outreach_zip` | `health_human_services/overdose_outreach_zip` | Polygon | How do overdose deaths and outreach compare by ZIP code? |
| `hospitals` | `health_human_services/hospitals` | Point | Where are the hospitals? |
| `vital_mortality_pd` | `health_human_services/vital_mortality_pd` | Polygon | How do deaths vary by planning district? |
| `vital_natality_pd` | `health_human_services/vital_natality_pd` | Polygon | How do births vary by planning district? |
| `vital_population_ct` | `health_human_services/vital_population_ct` | Polygon | How does population vary by census tract? |
| `vital_population_pd` | `health_human_services/vital_population_pd` | Polygon | How does population vary by planning district? |
| `vital_social_determinants_pd` | `health_human_services/vital_social_determinants_pd` | Polygon | How do social determinants of health vary by planning district? |
| `prep_providers` | `health_human_services/prep_providers` | Point | Where are the PrEP providers? |
| `ryan_white_hiv_treatment_centers` | `health_human_services/ryan_white_hiv_treatment_centers` | Point | Where are the Ryan White HIV treatment centers? |
| `sharps_drop_boxes` | `health_human_services/sharps_drop_boxes` | Point | Where are the sharps drop boxes? |
| `tobacco_retailer_density_caps` | `health_human_services/tobacco_retailer_density_caps` | Polygon | How many tobacco retailers may each area hold? |
| `pal_centers` | `public_safety/pal_centers` | Point | Where are the Police Athletic League centers? |
| `ppr_boat_launches` | `environment/ppr_boat_launches` | Point | Where are the PPR boat launches? |
| `ppr_hydration_stations` | `environment/ppr_hydration_stations` | Point | Where are the PPR hydration stations? |
| `ppr_playgrounds` | `environment/ppr_playgrounds` | Point | Where are the PPR playgrounds? |
| `ppr_properties` | `environment/ppr_properties` | Polygon | Which properties does PPR manage? |
| `ppr_spraygrounds` | `environment/ppr_spraygrounds` | Point | Where are the PPR spraygrounds? |
| `choice_neighborhoods` | `land_use_zoning/choice_neighborhoods` | Polygon | Where are the Choice Neighborhoods? |
| `complete_streets` | `transportation/complete_streets` | Line | Which Complete Streets type applies to a street? |
| `dor_easements` | `property/dor_easements` | Polygon | Where are the recorded easements? |
| `historic_streets` | `arts_culture_history/historic_streets` | Line | Which streets are historic? |
| `historic_streets_poly` | `arts_culture_history/historic_streets_poly` | Polygon | What area does each historic street cover? |
| `li_district_offices` | `economy/li_district_offices` | Point | Where are the L&I district offices? |
| `li_outstanding_fees` | `economy/li_outstanding_fees` | None | Which L&I fees and fines are unpaid? |
| `li_outdoor_advertising` | `land_use_zoning/li_outdoor_advertising` | Point | Where are the outdoor advertising signs? |
| `planning_districts` | `boundaries/planning_districts` | Polygon | Which planning district covers an address? |
| `zoning_rco` | `land_use_zoning/zoning_rco` | Polygon | Which Registered Community Organizations cover an address? |
| `sidewalk_cafe_by_right_area` | `land_use_zoning/sidewalk_cafe_by_right_area` | Polygon | Where are sidewalk cafes allowed by right? |
| `street_legal_cards` | `transportation/street_legal_cards` | Line | Which legal card records each street segment? |
| `street_name_aliases` | `transportation/street_name_aliases` | None | Which other names does a street have? |
| `traffic_pm_districts` | `transportation/traffic_pm_districts` | Polygon | Which traffic maintenance district covers an address? |
| `traffic_pm_districts_arc` | `transportation/traffic_pm_districts_arc` | Line | Where are the traffic maintenance district edges? |
| `vacant_block_percent_building` | `property/vacant_block_percent_building` | Polygon | What share of each block's buildings is likely vacant? |
| `vacant_block_percent_land` | `property/vacant_block_percent_land` | Polygon | What share of each block's lots is likely vacant? |
| `vacant_block_percent_combined` | `property/vacant_block_percent_combined` | Polygon | What share of each block's properties is likely vacant? |
| `zoning_steep_slope` | `land_use_zoning/zoning_steep_slope` | Polygon | Where does the steep slope protection apply? |
| `pac_complaints_2009_2012` | `public_safety/pac_complaints_2009_2012` | Point | Where were Police Advisory Commission complaints made? |
| `hex_911_calls` | `public_safety/hex_911_calls` | Polygon | How many 911 calls came from each hex? |
| `bus_shelters` | `transportation/bus_shelters` | Point | Where are the bus shelters? |
| `hex_commerce_safety_grants` | `economy/hex_commerce_safety_grants` | Polygon | How many Commerce safety and emergency grants fall in each hex? |
| `correctional_facilities_points` | `public_safety/correctional_facilities_points` | Point | Where are the correctional facilities? |
| `correctional_facilities` | `public_safety/correctional_facilities` | Polygon | What land do the correctional facilities occupy? |
| `courts` | `public_safety/courts` | Point | Where are the courts? |
| `fire_dept_facilities` | `public_safety/fire_dept_facilities` | Point | Where are the fire department facilities? |
| `hex_unsafe_complaints` | `public_safety/hex_unsafe_complaints` | Polygon | How many unsafe property complaints came from each hex? |
| `police_districts` | `boundaries/police_districts` | Polygon | Which police district covers an address? |
| `police_divisions` | `boundaries/police_divisions` | Polygon | Which police division covers an address? |
| `police_stations` | `public_safety/police_stations` | Point | Where are the police stations? |
| `ppr_help_locators` | `public_safety/ppr_help_locators` | Point | Where are the PPR help locator signs? |
| `school_crossing_guards` | `public_safety/school_crossing_guards` | Point | Where are the school crossing guards posted? |
| `wmof_secure_perimeter` | `public_safety/wmof_secure_perimeter` | Line | Where was the World Meeting of Families secure perimeter? |
| `wmof_secure_vehicle_perimeter` | `public_safety/wmof_secure_vehicle_perimeter` | Line | Where was the World Meeting of Families vehicle perimeter? |
| `market_value_analysis` | `property/market_value_analysis` | Polygon | Which market type does each block group have? |
| `arterial_streets` | `transportation/arterial_streets` | Line | Which streets are arterials? |
| `bridge_locations` | `transportation/bridge_locations` | Point | Where are the bridges? |
| `city_owned_bridges` | `transportation/city_owned_bridges` | Point | Which bridges does the City own? |
| `curbs` | `transportation/curbs` | Polygon | Where are the curbs? |
| `curbs_no_cartways` | `transportation/curbs_no_cartways` | Polygon | Where are the curbs, without the cartways? |
| `curblines` | `transportation/curblines` | Line | Where are the curb lines? |
| `existing_trails` | `transportation/existing_trails` | Line | Where are the existing trails? |
| `highway_districts` | `transportation/highway_districts` | Polygon | Which highway district covers an address? |
| `highway_districts_arc` | `transportation/highway_districts_arc` | Line | Where are the highway district edges? |
| `highway_sections` | `transportation/highway_sections` | Polygon | Which highway section covers an address? |
| `highway_subsections` | `transportation/highway_subsections` | Polygon | Which highway subsection covers an address? |
| `highway_subsections_arc` | `transportation/highway_subsections_arc` | Line | Where are the highway subsection edges? |
| `intersection_controls` | `transportation/intersection_controls` | Point | Which control does each intersection have? |
| `paving_plan_2015` | `transportation/paving_plan_2015` | Line | Which streets did the 2015 paving plan cover? |
| `railroad_lines` | `transportation/railroad_lines` | Line | Where are the railroad lines? |
| `snow_emergency_routes` | `transportation/snow_emergency_routes` | Line | Which streets are snow emergency routes? |
| `lane_closures_utility` | `transportation/lane_closures_utility` | Point | Where are the emergency utility lane closures? |
| `lane_closures` | `transportation/lane_closures` | Line | Which lanes are closed? |
| `streets_composite` | `transportation/streets_composite` | Line | Which street attributes apply to each segment? |
| `traffic_calming_devices` | `transportation/traffic_calming_devices` | Point | Where are the traffic calming devices? |
| `traffic_districts` | `transportation/traffic_districts` | Polygon | Which traffic district covers an address? |
| `traffic_districts_arc` | `transportation/traffic_districts_arc` | Line | Where are the traffic district edges? |
| `wmof_traffic_box` | `public_safety/wmof_traffic_box` | Polygon | Where was the World Meeting of Families traffic box? |
| `ppd_car_ped_stops` | `public_safety/ppd_car_ped_stops` | Point | Where and how often does the police stop pedestrians and vehicles? |
| `li_case_investigations` | `land_use_zoning/li_case_investigations` | Point | Which properties did L&I investigate for property maintenance violations? |
| `li_complaints` | `land_use_zoning/li_complaints` | Point | Which properties get complaints to L&I, and for what? |
| `li_clean_seal` | `land_use_zoning/li_clean_seal` | Point | Which properties did the L&I Clean & Seal Unit clean and seal? |
| `li_appeals` | `land_use_zoning/li_appeals` | Point | Which properties have appeals of L&I violations or permit refusals? |
| `li_court_appeals` | `land_use_zoning/li_court_appeals` | None | Which appeals went to court, and what was the result? |
| `li_trade_licenses` | `land_use_zoning/li_trade_licenses` | None | Who holds a trade license, and is it current? |
| `li_com_act_licenses` | `economy/li_com_act_licenses` | None | Which entities hold a Commercial Activity License? |
| `city_employee_earnings` | `economy/city_employee_earnings` | None | What did City employees earn, by department and quarter? |
| `streets_code_violation_notices` | `environment/streets_code_violation_notices` | Point | Where does the Streets Department issue code violation notices, and for what? |
| `pwd_inlets` | `environment/pwd_inlets` | Point | Where are the stormwater and wastewater inlets? |
| `big_belly_trash_bin_usage` | `environment/big_belly_trash_bin_usage` | None | How full do the Big Belly trash bins get, and how often? |
| `campfin_expenditures` | `elections_politics/campfin_expenditures` | None | What did campaigns spend money on? |
| `campfin_unpaid_debts` | `elections_politics/campfin_unpaid_debts` | None | Which campaigns carry unpaid debt? |
| `campfin_balances` | `elections_politics/campfin_balances` | None | What balance did each filer report for a cycle? |
| `campfin_summary` | `elections_politics/campfin_summary` | None | Which filers report, and over what dates? |
| `li_board_decisions` | `land_use_zoning/li_board_decisions` | None | What did the appeal boards decide on an appeal? |
| `campfin_transactions` | `elections_politics/campfin_transactions` | None | Who gave and spent money in Philadelphia elections? |
| `campfin_contributions` | `elections_politics/campfin_contributions` | None | Who contributed to which campaigns? |
| `pwd_gsi_planning_parcels` | `environment/pwd_gsi_planning_parcels` | Polygon | Which parcels does PWD plan for green stormwater infrastructure? |
| `ppr_districts_2018` | `boundaries/ppr_districts_2018` | Polygon | Which Parks & Recreation district covers an area? |
| `ppr_districts_2011` | `boundaries/ppr_districts_2011` | Polygon | Which Parks & Recreation district covered an area in 2011? |
| `universities_colleges` | `property/universities_colleges` | Polygon | Where are the universities and colleges in Philadelphia? |
| `hex_abandoned_vehicles` | `environment/hex_abandoned_vehicles` | Polygon | Where do 311 abandoned vehicle requests cluster? |
| `aerial_tile_index_2020` | `environment/aerial_tile_index_2020` | Polygon | Which 2020 aerial image tile covers a place? |
| `aerial_tile_index_2019` | `environment/aerial_tile_index_2019` | Polygon | Which 2019 aerial image tile covers a place? |
| `aerial_tile_index_2018` | `environment/aerial_tile_index_2018` | Polygon | Which 2018 aerial image tile covers a place? |
| `aerial_tile_index_2017` | `environment/aerial_tile_index_2017` | Polygon | Which 2017 aerial image tile covers a place? |
| `aerial_tile_index_2016` | `environment/aerial_tile_index_2016` | Polygon | Which 2016 aerial image tile covers a place? |
| `aerial_tile_index_2015` | `environment/aerial_tile_index_2015` | Polygon | Which 2015 aerial image tile covers a place? |
| `aerial_tile_index_2014` | `environment/aerial_tile_index_2014` | Polygon | Which 2014 aerial image tile covers a place? |
| `aerial_tile_index_2012` | `environment/aerial_tile_index_2012` | Polygon | Which 2012 aerial image tile covers a place? |
| `aerial_tile_index_2011` | `environment/aerial_tile_index_2011` | Polygon | Which 2011 aerial image tile covers a place? |
| `aerial_tile_index_2010` | `environment/aerial_tile_index_2010` | Polygon | Which 2010 aerial image tile covers a place? |
| `aerial_tile_index_2009` | `environment/aerial_tile_index_2009` | Polygon | Which 2009 aerial image tile covers a place? |
| `aerial_tile_index_2008` | `environment/aerial_tile_index_2008` | Polygon | Which 2008 aerial image tile covers a place? |
| `aerial_tile_index_2005` | `environment/aerial_tile_index_2005` | Polygon | Which 2005 aerial image tile covers a place? |
| `aerial_tile_index_2004` | `environment/aerial_tile_index_2004` | Polygon | Which 2004 aerial image tile covers a place? |
| `aerial_tile_index_2000` | `environment/aerial_tile_index_2000` | Polygon | Which 2000 aerial image tile covers a place? |
| `aerial_tile_index_1996` | `environment/aerial_tile_index_1996` | Polygon | Which 1996 aerial image tile covers a place? |
| `litter_index_2015` | `environment/litter_index_2015` | Polygon | How littered was each area in 2015? |
| `litter_index_2007_2014` | `environment/litter_index_2007_2014` | Polygon | How littered was each area before 2015? |
| `fema_floodplain_2023` | `environment/fema_floodplain_2023` | Polygon | Which places are in the 2023 FEMA flood zones? |
| `fema_100_flood_plain` | `environment/fema_100_flood_plain` | Polygon | Which places are in the FEMA 100-year flood plain? |
| `fema_500_flood_plain` | `environment/fema_500_flood_plain` | Polygon | Which places are in the FEMA 500-year flood plain? |
| `fema_100_flood_plain_2007` | `environment/fema_100_flood_plain_2007` | Polygon | Which places were in the 2007 FEMA 100-year flood plain? |
| `fema_500_flood_plain_2007` | `environment/fema_500_flood_plain_2007` | Polygon | Which places were in the 2007 FEMA 500-year flood plain? |
| `pwd_gsi_planning_districts` | `environment/pwd_gsi_planning_districts` | Polygon | Which green stormwater planning district covers an area? |
| `pwd_gsi_private_regs` | `environment/pwd_gsi_private_regs` | Point | Where are private projects built under the stormwater regulations? |
| `pwd_gsi_private_retrofit` | `environment/pwd_gsi_private_retrofit` | Point | Where are private stormwater retrofit projects? |
| `pwd_gsi_public_points` | `environment/pwd_gsi_public_points` | Point | Where are public green stormwater projects? |
| `pwd_gsi_public_streets` | `environment/pwd_gsi_public_streets` | Line | Which streets have public green stormwater projects? |
| `energy_benchmarking_reported_2024` | `environment/energy_benchmarking_reported_2024` | Point | What energy use did large buildings report for 2024? |
| `energy_benchmarking_not_reported_2024` | `environment/energy_benchmarking_not_reported_2024` | Point | Which large buildings did not report energy use for 2024? |
| `energy_benchmarking_reported_2023` | `environment/energy_benchmarking_reported_2023` | Point | What energy use did large buildings report for 2023? |
| `energy_benchmarking_not_reported_2023` | `environment/energy_benchmarking_not_reported_2023` | Point | Which large buildings did not report energy use for 2023? |
| `energy_benchmarking_reported_2022` | `environment/energy_benchmarking_reported_2022` | Point | What energy use did large buildings report for 2022? |
| `energy_benchmarking_not_reported_2022` | `environment/energy_benchmarking_not_reported_2022` | Point | Which large buildings did not report energy use for 2022? |
| `energy_benchmarking_reported_2021` | `environment/energy_benchmarking_reported_2021` | Point | What energy use did large buildings report for 2021? |
| `energy_benchmarking_not_reported_2021` | `environment/energy_benchmarking_not_reported_2021` | Point | Which large buildings did not report energy use for 2021? |
| `energy_benchmarking_reported_2020` | `environment/energy_benchmarking_reported_2020` | Point | What energy use did large buildings report for 2020? |
| `energy_benchmarking_not_reported_2020` | `environment/energy_benchmarking_not_reported_2020` | Point | Which large buildings did not report energy use for 2020? |
| `energy_benchmarking_reported_2019` | `environment/energy_benchmarking_reported_2019` | Point | What energy use did large buildings report for 2019? |
| `energy_benchmarking_not_reported_2019` | `environment/energy_benchmarking_not_reported_2019` | Point | Which large buildings did not report energy use for 2019? |
| `energy_benchmarking_reported_2018` | `environment/energy_benchmarking_reported_2018` | Point | What energy use did large buildings report for 2018? |
| `energy_benchmarking_not_reported_2018` | `environment/energy_benchmarking_not_reported_2018` | Point | Which large buildings did not report energy use for 2018? |
| `litter_index_blocks` | `environment/litter_index_blocks` | Line | How littered is each block? |
| `litter_index_neighborhoods` | `environment/litter_index_neighborhoods` | Polygon | How littered is each neighborhood? |
| `pwd_major_watersheds` | `environment/pwd_major_watersheds` | Polygon | Which major watershed drains a place in Philadelphia? |
| `pwd_major_watersheds_regional` | `environment/pwd_major_watersheds_regional` | Polygon | Which major watershed drains a place in the region? |
| `ppr_tree_canopy_change` | `environment/ppr_tree_canopy_change` | Polygon | Where did tree canopy grow or shrink from 2008 to 2018? |
| `pwd_parcels` | `property/pwd_parcels` | Polygon | What is the stormwater billing parcel of an address? |
| `pwd_rain_barrels` | `environment/pwd_rain_barrels` | Point | Where has PWD installed rain barrels? |
| `pwd_rain_check_sites` | `environment/pwd_rain_check_sites` | Point | Where are the Rain Check installations? |
| `pwd_rain_gauges` | `environment/pwd_rain_gauges` | Point | Where are the PWD rain gauges? |
| `pwd_stormwater_practices` | `environment/pwd_stormwater_practices` | Polygon | Where are the stormwater management practices and what type is each? |
| `pwd_stormwater_outfalls` | `environment/pwd_stormwater_outfalls` | Point | Where are the stormwater outfalls? |
| `pwd_soak_it_up_sites` | `environment/pwd_soak_it_up_sites` | Point | Where did PWD give Soak It Up grants? |
| `watercourses_protected_lines` | `environment/watercourses_protected_lines` | Line | Which streams are designated for protection? |
| `watercourses_protected_polygons` | `environment/watercourses_protected_polygons` | Polygon | Which water bodies are designated for protection? |
| `free_meal_sites` | `health_human_services/free_meal_sites` | Point | Where can people get free food and meals? |
| `ppr_playstreets` | `health_human_services/ppr_playstreets` | Point | Where are the Playstreets? |
| `ppr_playstreets_centerline` | `health_human_services/ppr_playstreets_centerline` | Line | Which street segments are Playstreets? |
| `vision_zero_high_injury_network` | `transportation/vision_zero_high_injury_network` | Line | Which streets are on the Vision Zero High Injury Network? |
| `crashes_2020_2024` | `public_safety/crashes_2020_2024` | Point | Where did traffic crashes happen from 2020 to 2024? |
| `crashes_2019_2023` | `public_safety/crashes_2019_2023` | Point | Where did traffic crashes happen from 2019 to 2023? |
| `crashes_2018_2022` | `public_safety/crashes_2018_2022` | Point | Where did traffic crashes happen from 2018 to 2022? |
| `crashes_2016_2020` | `public_safety/crashes_2016_2020` | Point | Where did traffic crashes happen from 2016 to 2020? |
| `ops_grant_awards` | `public_safety/ops_grant_awards` | Point | Which organizations got anti-violence and overdose prevention grants? |
| `ops_grant_service_areas` | `public_safety/ops_grant_service_areas` | Polygon | Which areas do the anti-violence and overdose prevention grants serve? |
| `hex_traffic_calming` | `transportation/hex_traffic_calming` | Polygon | Where do traffic calming devices cluster? |
| `clip_vacant_lot_cleanups` | `property/clip_vacant_lot_cleanups` | Polygon | Which vacant lots has CLIP cleaned? |
| `pa_municipal_waste_operations` | `environment/pa_municipal_waste_operations` | Point | Where are the permitted municipal waste facilities in Pennsylvania? |
| `pa_residual_waste_operations` | `environment/pa_residual_waste_operations` | Point | Where are the permitted residual waste facilities in Pennsylvania? |
| `pa_ambulatory_surgical_centers` | `health_human_services/pa_ambulatory_surgical_centers` | Point | Where are the licensed ambulatory surgical centers? |
| `pa_birth_centers` | `health_human_services/pa_birth_centers` | Point | Where are the licensed birth centers? |
| `pa_drug_alcohol_treatment` | `health_human_services/pa_drug_alcohol_treatment` | Point | Where are the licensed drug and alcohol treatment facilities? |
| `pa_home_health_agencies` | `health_human_services/pa_home_health_agencies` | Point | Where are the licensed home health agencies? |
| `pa_hospices` | `health_human_services/pa_hospices` | Point | Where are the licensed hospices? |
| `pa_hospitals` | `health_human_services/pa_hospitals` | Point | Where are the licensed hospitals? |
| `pa_intermediate_care_facilities` | `health_human_services/pa_intermediate_care_facilities` | Point | Where are the licensed intermediate care facilities? |
| `pa_medical_marijuana_dispensaries` | `health_human_services/pa_medical_marijuana_dispensaries` | Point | Where are the medical marijuana dispensaries? |
| `pa_nursing_homes` | `health_human_services/pa_nursing_homes` | Point | Where are the licensed nursing homes? |
| `pa_physical_speech_therapy` | `health_human_services/pa_physical_speech_therapy` | Point | Where are the licensed physical and speech therapy facilities? |
| `pa_psychiatric_residential_treatment` | `health_human_services/pa_psychiatric_residential_treatment` | Point | Where are the psychiatric residential treatment facilities? |
| `pa_congressional_districts` | `elections_politics/pa_congressional_districts` | Polygon | Which U.S. congressional district covers a place in Pennsylvania? |
| `pa_municipalities` | `boundaries/pa_municipalities` | Polygon | Which Pennsylvania municipality is a place in? |
| `pa_house_districts` | `elections_politics/pa_house_districts` | Polygon | Which state House district covers a place in Pennsylvania? |
| `pa_senate_districts` | `elections_politics/pa_senate_districts` | Polygon | Which state Senate district covers a place in Pennsylvania? |
| `air_quality_index_days` | `environment/air_quality_index_days` | None | How many days a year had good, moderate or unhealthy air? |
| `residential_parking_permits_by_district` | `transportation/residential_parking_permits_by_district` | None | How many active residential parking permits does each district have? |
| `usgs_topo_faults` | `environment/usgs_topo_faults` | Line | Where are the mapped fault lines in north and northwest Philadelphia? |
| `usgs_topo_fill_areas` | `environment/usgs_topo_fill_areas` | Polygon | Where was land filled during the last century in the Frankford and Germantown quadrangles? |
| `usgs_topo_geology` | `environment/usgs_topo_geology` | Polygon | Which geologic unit lies under a place in the Frankford and Germantown quadrangles? |
| `bike_connector_streets_2012` | `transportation/bike_connector_streets_2012` | Line | Which streets connect the bike network? |
| `bike_network_2012` | `transportation/bike_network_2012` | Line | What did the bike network look like in 2012? |
| `bike_regional_connections_2012` | `transportation/bike_regional_connections_2012` | Line | Which routes connect the city's bike network to the region? |
| `bike_trails_sidepaths_2012` | `transportation/bike_trails_sidepaths_2012` | Line | Where are the trails and sidepaths in the 2012 bike network? |
| `philadelphia_neighborhoods` | `boundaries/philadelphia_neighborhoods` | Polygon | Which neighborhood is a place in? |
| `pennypack_park_trails` | `environment/pennypack_park_trails` | Line | Where are the trails in Pennypack Park? |
| `monument_lab_2017` | `arts_culture_history/monument_lab_2017` | Point | What monuments did people propose in the 2017 exhibition, and where? |
| `monument_lab_2015` | `arts_culture_history/monument_lab_2015` | Point | What monuments did people propose in the 2015 discovery phase, and where? |
| `land_bank_projects` | `property/land_bank_projects` | None | Which projects has the Land Bank approved, and for whom? |
| `land_bank_properties` | `property/land_bank_properties` | None | Which properties does the Land Bank hold or convey? |
| `bullet_voting_2015_democratic` | `elections_politics/bullet_voting_2015_democratic` | None | How often did voters bullet-vote in the 2015 Democratic primary? |
| `bullet_voting_2015_republican` | `elections_politics/bullet_voting_2015_republican` | None | How often did voters bullet-vote in the 2015 Republican primary? |
| `cha_2017_planning_districts` | `health_human_services/cha_2017_planning_districts` | None | How do health indicators differ between planning districts? |
| `cha_2017_racial_disparity` | `health_human_services/cha_2017_racial_disparity` | None | How do health indicators differ by race and ethnicity? |
| `cha_2017_citywide_over_time` | `health_human_services/cha_2017_citywide_over_time` | None | How did citywide health indicators change over time? |
| `cha_2017_top_10_cities` | `health_human_services/cha_2017_top_10_cities` | None | How does Philadelphia compare with the ten largest US cities? |
| `community_services` | `health_human_services/community_services` | None | Which community service organizations are listed, and what do they offer? |
| `police_complaints_2018_07` | `public_safety/police_complaints_2018_07` | None | Which complaints against police did the City publish in July 2018? |
| `police_complaint_findings_2018_07` | `public_safety/police_complaint_findings_2018_07` | None | What findings and discipline followed each complaint in the July 2018 data? |
| `police_complaint_complainants_2018_07` | `public_safety/police_complaint_complainants_2018_07` | None | Who filed the complaints in the July 2018 data? |
| `percent_for_art_public` | `arts_culture_history/percent_for_art_public` | Polygon | Where are the Percent for Art works? |
| `historicdistricts_local` | `arts_culture_history/historicdistricts_local` | Polygon | Which local historic district is a place in? |
| `historic_sites_philreg` | `arts_culture_history/historic_sites_philreg` | Polygon | Is a property on the Philadelphia Register of Historic Places? |
| `operating_budget_fy_2015_adopted` | `economy/operating_budget_fy_2015_adopted` | None | How was the FY2015 adopted budget spread across departments? |
| `operating_budget_fy_2015_current_estimate` | `economy/operating_budget_fy_2015_current_estimate` | None | What was the current estimate of FY2015 spending by department? |
| `operating_budget_fy_2016_adopted` | `economy/operating_budget_fy_2016_adopted` | None | How was the FY2016 adopted budget spread across departments? |
| `operating_budget_fy_2016_proposed` | `economy/operating_budget_fy_2016_proposed` | None | What did the FY2016 proposed budget give each department? |
| `operating_budget_fy_2017_proposed` | `economy/operating_budget_fy_2017_proposed` | None | What did the FY2017 proposed budget give each department? |
| `operating_budget_fy_2018_proposed` | `economy/operating_budget_fy_2018_proposed` | None | What did the FY2018 proposed budget give each department? |
| `operating_budget_fy_2019_proposed` | `economy/operating_budget_fy_2019_proposed` | None | What did the FY2019 proposed budget give each department? |
| `registered_local_businesses` | `economy/registered_local_businesses` | None | Which businesses are registered with the City as local businesses? |
| `hr_job_class` | `economy/hr_job_class` | None | What civil service job classes does the City have? |
| `hr_pay_range` | `economy/hr_pay_range` | None | What is the pay range of a civil service pay grade? |
| `homes_saved` | `property/homes_saved` | None | How many homes did the foreclosure prevention program save? |
| `beverage_tax_registration_data` | `economy/beverage_tax_registration_data` | None | Which distributors and dealers are registered for the beverage tax? |
| `hr_residency_waiver` | `economy/hr_residency_waiver` | None | Which City positions received a residency waiver? |
| `covid_cases_by_age` | `health_human_services/covid_cases_by_age` | None | How were COVID cases spread across age groups? |
| `covid_cases_by_date` | `health_human_services/covid_cases_by_date` | None | How many COVID tests and cases were there each day? |
| `covid_cases_by_outcome` | `health_human_services/covid_cases_by_outcome` | None | How many COVID cases led to hospitalization or death? |
| `covid_cases_by_race` | `health_human_services/covid_cases_by_race` | None | How were COVID cases spread across race and ethnicity? |
| `covid_cases_by_sex` | `health_human_services/covid_cases_by_sex` | None | How were COVID cases spread by sex? |
| `covid_cases_by_zip` | `health_human_services/covid_cases_by_zip` | None | How many COVID cases did each ZIP code have? |
| `covid_vaccine_totals` | `health_human_services/covid_vaccine_totals` | None | How many people received a COVID vaccine? |
| `covid_vaccines_by_age` | `health_human_services/covid_vaccines_by_age` | None | How were COVID vaccinations spread across age groups? |
| `covid_vaccines_by_census_tract` | `health_human_services/covid_vaccines_by_census_tract` | Polygon | How many people in each census tract received a COVID vaccine? |
| `covid_vaccines_by_race` | `health_human_services/covid_vaccines_by_race` | None | How were COVID vaccinations spread across race and ethnicity? |
| `covid_vaccines_by_sex` | `health_human_services/covid_vaccines_by_sex` | None | How were COVID vaccinations spread by sex? |
| `covid_vaccines_by_zip` | `health_human_services/covid_vaccines_by_zip` | None | How many people in each ZIP code received a COVID vaccine? |
| `eop_avi_nonpubworks_pubprop_streets_water` | `economy/eop_avi_nonpubworks_pubprop_streets_water` | None | What participation goals did aviation, public property, streets and water contracts set? |
| `eop_ohcd_pidc` | `economy/eop_ohcd_pidc` | None | What participation goals did OHCD and PIDC projects set? |
| `eop_private_np` | `economy/eop_private_np` | None | What participation goals did private and nonprofit projects set? |
| `oeo_registry` | `economy/oeo_registry` | None | Which businesses are certified minority, women or disabled owned? |
| `child_blood_lead_levels_by_ct` | `health_human_services/child_blood_lead_levels_by_ct` | Polygon | How many children in each census tract had elevated blood lead? |
| `child_blood_lead_levels_by_zip` | `health_human_services/child_blood_lead_levels_by_zip` | Polygon | How many children in each ZIP code had elevated blood lead? |
| `esl_class_locations` | `health_human_services/esl_class_locations` | Point | Where can adults take English as a Second Language classes? |
| `election_worker_general` | `elections_politics/election_worker_general` | None | Who worked at the polls on Election Day? |
| `neighborhood_energy_centers` | `environment/neighborhood_energy_centers` | Point | Where are the Neighborhood Energy Centers? |
| `ppr_adult_exercise_equipment` | `environment/ppr_adult_exercise_equipment` | Point | Where is adult exercise equipment in City parks? |
| `pwd_customer_service_calls` | `environment/pwd_customer_service_calls` | None | Why do customers call the Water Department? |
| `recyclebank_participation` | `environment/recyclebank_participation` | Point | How much did households take part in RecycleBank? |
| `recycling_and_donations` | `environment/recycling_and_donations` | Point | Where can people recycle or donate items? |
| `retrofitted_homes` | `environment/retrofitted_homes` | None | How many homes were retrofitted for energy savings? |
| `pdp_state_releases` | `health_human_services/pdp_state_releases` | None | How many people were released to Philadelphia from state prison and jail? |
| `ppr_tennis_courts` | `environment/ppr_tennis_courts` | Point | Where are the City's public tennis courts? |
| `parking_meter_and_kiosk_inventory` | `transportation/parking_meter_and_kiosk_inventory` | None | Where were parking meters and kiosks in 2015? |
| `red_light_camera_locations` | `public_safety/red_light_camera_locations` | None | Where are the red light cameras? |
| `streetcenterline_hin` | `transportation/streetcenterline_hin` | Line | Which streets were on the 2017 Vision Zero High Injury Network? |
| `exterior_violation_cleanups` | `property/exterior_violation_cleanups` | Point | Where did the City clean up exterior violations? |
| `valet_parking_locations` | `transportation/valet_parking_locations` | None | Where were valet parking locations? |
| `fatal_crashes` | `transportation/fatal_crashes` | Point | Where and when did fatal crashes happen? |
| `residential_parking_permit_blocks` | `transportation/residential_parking_permit_blocks` | Point | Which blocks are in residential permit parking districts? |
| `enterprise_zones_2012` | `economy/enterprise_zones_2012` | Polygon | Where were the City's enterprise zones? |
| `pa_school_districts` | `boundaries/pa_school_districts` | Polygon | Which Pennsylvania school district is a place in? |
| `pa_tornadoes_1950_2004` | `environment/pa_tornadoes_1950_2004` | Point | Where did tornadoes touch down in Pennsylvania? |
| `riparian_buffers_se_pa_2000` | `environment/riparian_buffers_se_pa_2000` | Line | Which stream banks in southeastern Pennsylvania lacked a forest buffer in 2000? |
| `riparian_buffer_assessment_2012` | `environment/riparian_buffer_assessment_2012` | Line | Which stream banks in Philadelphia, Bucks and Montgomery lacked a forest buffer in 2012? |
| `pa_at_grade_intersections` | `transportation/pa_at_grade_intersections` | Point | Where are the at-grade intersections on Pennsylvania roads? |
| `pa_bridges` | `transportation/pa_bridges` | Point | Where are Pennsylvania's bridges, and what condition are they in? |
| `pa_interstate_mile_markers` | `transportation/pa_interstate_mile_markers` | Point | Where are the mile markers on Pennsylvania interstates? |
| `pa_rail_lines` | `transportation/pa_rail_lines` | Line | Where are Pennsylvania's rail lines? |
| `pa_railroad_crossings` | `transportation/pa_railroad_crossings` | Point | Where do roads cross rail lines in Pennsylvania? |
| `pa_state_roads` | `transportation/pa_state_roads` | Line | Which roads does the state own and maintain? |
| `pa_state_roads_administrative` | `transportation/pa_state_roads_administrative` | Line | How are state roads split into administrative segments? |
| `pa_traffic_counts` | `transportation/pa_traffic_counts` | Line | How much traffic does a state road carry? |
| `pa_tip_lines` | `transportation/pa_tip_lines` | Line | Which road projects are planned along a corridor? |
| `pa_tip_points` | `transportation/pa_tip_points` | Point | Which transportation projects are planned at a location? |
| `pa_drain_pipes` | `environment/pa_drain_pipes` | Point | Where are PennDOT's drain pipes? |
| `impervious_surfaces_2015` | `environment/impervious_surfaces_2015` | Polygon | Where are the impervious surfaces in Philadelphia? |
| `pa_local_roads` | `transportation/pa_local_roads` | Line | Which local roads does a municipality own? |
| `pa_soils` | `environment/pa_soils` | Polygon | Which soil map unit is a place in? |
| `septa_expenses_by_company` | `transportation/septa_expenses_by_company` | None | How much does each SEPTA company spend by category? |
| `septa_financial_projections` | `transportation/septa_financial_projections` | None | What revenue, expense and subsidy does SEPTA project? |
| `septa_expenses` | `transportation/septa_expenses` | None | How much does each SEPTA department spend? |
| `osm_businesses_no_website` | `economy/osm_businesses_no_website` | Point | Which Philadelphia businesses have no website listed? |
| `osm_restaurants` | `economy/osm_restaurants` | Point | Where are the restaurants in Philadelphia? |
| `land_cover_2008` | `environment/land_cover_2008` | Raster | What covers the ground at a place: trees, grass, buildings or pavement? |
| `septa_gtfs_bus` | `transportation/septa_gtfs_bus` | Line | Which SEPTA bus, trolley and Metro routes serve a stop, and when? |
| `septa_gtfs_rail` | `transportation/septa_gtfs_rail` | Line | Which Regional Rail trains stop at a station, and when? |
| `patco_gtfs` | `transportation/patco_gtfs` | Line | When does the PATCO train stop at each station? |
| `sdp_catchments_es` | `education/sdp_catchments_es` | Polygon | Which elementary school serves an address? |
| `sdp_catchments_ms` | `education/sdp_catchments_ms` | Polygon | Which middle school serves an address? |
| `sdp_catchments_hs` | `education/sdp_catchments_hs` | Polygon | Which high school serves an address? |
| `sdp_school_lists` | `education/sdp_school_lists` | None | Which schools operated in a school year, with their codes, grades, governance and address? |
| `sdp_pre_schools` | `education/sdp_pre_schools` | None | Which sites offered District pre-kindergarten in a school year, and where? |
| `sdp_enrollment_by_school` | `education/sdp_enrollment_by_school` | None | How many students were enrolled in each school and grade, and what are their demographics? |
| `sdp_enrollment_by_district` | `education/sdp_enrollment_by_district` | None | How many students were enrolled across the District and each sector, by grade, and what are their demographics? |
| `nlcd_tree_canopy` | `environment/nlcd_tree_canopy` | Raster | What percent of each 30-meter pixel in Pennsylvania was under tree canopy, by year from 2011 to 2021? |
| `pa_tree_canopy_2006_2008` | `environment/pa_tree_canopy_2006_2008` | Raster | Which square meters of Pennsylvania were under tree canopy in 2006 to 2008? |
| `pa_land_cover_2013` | `environment/pa_land_cover_2013` | Raster | What covered each square meter of Pennsylvania in 2013? |
| `drb_land_cover_2013` | `environment/drb_land_cover_2013` | Raster | What covered each square meter of the Delaware River Basin and the counties around it in 2013? |
| `open_door_index` | `elections_politics/open_door_index` | None | Which Philadelphia public bodies document practices that let Disabled residents take part in their meetings? |
| `septa_elevator_outage_history` | `transportation/septa_elevator_outage_history` | None | Which SEPTA elevators were out of service, and from when to when? |
| `septa_elevator_outage_checks` | `transportation/septa_elevator_outage_checks` | None | On which days did the logger of SEPTA elevator outages check in, and how many elevators were out? |
| `commodities_contracts` | `economy/commodities_contracts` | None | Which supply, equipment and public works contracts did the City pay in a fiscal quarter? |
| `professional_services_contracts` | `economy/professional_services_contracts` | None | Which professional services contracts did the City have in a fiscal quarter, with whom and for how much? |
| `philadelphia_budget` | `economy/philadelphia_budget` | None | How much did the City budget and spend by fund, department and class in a fiscal year? |
| `crashes_annual` | `public_safety/crashes_annual` | Point | Where and when did traffic crashes happen in each year since 2006, interstates included? |
| `crashes_2021_2025` | `public_safety/crashes_2021_2025` | Point | Where did traffic crashes happen from 2021 to 2025? |
| `crashes_2013_2017_vision_zero` | `public_safety/crashes_2013_2017_vision_zero` | Point | Where did traffic crashes off the interstates happen from 2013 to 2017, for Vision Zero? |
| `topographic_contours_10ft` | `environment/topographic_contours_10ft` | Line | Where do the 10-foot contour lines of ground elevation run in Philadelphia, in 1996, 2004, 2015 or 2018? |
| `topographic_contours_1ft` | `environment/topographic_contours_1ft` | Line | Where do the 1-foot contour lines of ground elevation run in Philadelphia, in 2015, 2022 or 2025? |
| `topographic_contours_2ft` | `environment/topographic_contours_2ft` | Line | Where do the 2-foot contour lines of ground elevation run in Philadelphia, in 2004, 2015 or 2018? |
| `digital_elevation_model` | `environment/digital_elevation_model` | Raster | How high is the ground at a place in Philadelphia, by survey year from 2008 to 2025? |
| `lidar_point_cloud` | `environment/lidar_point_cloud` | Point cloud | What are the LiDAR points of a place in Philadelphia, with their heights and classes, by survey year? |

A collection's files sit under its path: `<path>/<collection>.parquet`.

Each collection has its own `AGENTS.md` with schema notes and worked queries.

## Data access patterns

Read any collection directly over HTTP with DuckDB. Use `data.source.coop` for
byte fetches; `source.coop` serves the human-readable pages.

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*)
FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/'
  || 'land_use_zoning/zoning_basedistricts/zoning_basedistricts.parquet'
);
```

### Geometry

DuckDB's spatial extension reads the `geometry` column natively. Do not wrap it
in `ST_GeomFromWKB`, which fails with a binder error because the column is
already a `GEOMETRY`:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

-- correct: areas over 1,000 square feet
SELECT count(*) FROM read_parquet(getvariable('base') || '/land_use_zoning/land_use/land_use.parquet')
WHERE ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true)) > 1000;
```

Coordinates are degrees, so `ST_Area(geometry)` returns square degrees. A
threshold in square metres or square feet on that value silently matches
nothing. Reproject to
EPSG:2272 (Pennsylvania South, US survey feet) before you measure. Name the
source as `'OGC:CRS84'` and pass `true` as the fourth argument, so DuckDB
reads the axes as longitude, latitude. DuckDB 2.0 refuses `ST_Transform`
without that argument unless you `SET geometry_always_xy = true`.

The `Shape__Area` and `Shape__Length` columns are a different case. The
publisher computed them in its own Web Mercator CRS, so they are metres that
run about 1.7x larger than ground truth at Philadelphia's latitude.

### Joining collections

Two joins are attested and verified against the published data.

**Zoning codes to their meanings.** Every base district row finds its
description:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT z.long_code, d.code_description, count(*) AS polygons
FROM read_parquet(getvariable('base') || '/land_use_zoning/zoning_basedistricts/zoning_basedistricts.parquet') z
JOIN read_parquet(getvariable('base') || '/land_use_zoning/zoning_descriptions/zoning_descriptions.parquet') d
  ON z.long_code = d.new_code
GROUP BY 1, 2 ORDER BY 3 DESC;
```

**Vacancy to parcels, by address.** Most vacancy rows find a parcel by
normalized address. Some addresses match more than one parcel, so the join
below can return more rows than there are vacancy rows:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT v.address, v.land_rank, p.basereg
FROM read_parquet(getvariable('base') || '/property/vacant_indicators_land/vacant_indicators_land.parquet') v
JOIN read_parquet(getvariable('base') || '/property/dor_parcel/dor_parcel.parquet') p
  ON upper(trim(v.address)) = upper(trim(p.addr_std));
```

Identifier columns do **not** join across collections, which is worth stating
plainly because their names suggest otherwise. `opa_id` in the vacancy
collections is an Office of Property Assessment account number and matches
nothing in `dor_parcel.pin`, a Department of Records parcel identifier: the
join returns zero rows. `parcel_id_num` in `li_building_footprints` holds Water
Department (`PWD`) and Department of Records (`DOR`) identifiers, and it
rarely matches `dor_parcel.basereg`. Join on normalized address, or join spatially.

**Spatially**, when no shared key exists. Intersect a centroid against the
containing polygon rather than polygon-to-polygon, which is both faster and
free of edge-touching false positives:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT c.district, count(*) AS vacant_parcels
FROM read_parquet(getvariable('base') || '/property/vacant_indicators_land/vacant_indicators_land.parquet') v
JOIN read_parquet(getvariable('base') || '/boundaries/council_districts_2024/council_districts_2024.parquet') c
  ON ST_Intersects(c.geometry, ST_Centroid(v.geometry))
GROUP BY 1 ORDER BY 2 DESC;
```

This returns a real result. Vacant land concentrates in a few districts, and
some districts hold very little of it.

The vacancy collections also carry `councildistrict` and `zoningbasedistrict`
as plain columns, so aggregating them by district needs no spatial join at all.

## Cross-collection questions

**Where is vacant land zoned for housing?** This query counts vacant land use
parcels by the zoning group beneath them:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT z.zoninggroup, count(*) AS vacant_parcels
FROM read_parquet(getvariable('base') || '/land_use_zoning/land_use/land_use.parquet') l
JOIN read_parquet(getvariable('base') || '/land_use_zoning/zoning_basedistricts/zoning_basedistricts.parquet') z
  ON ST_Intersects(z.geometry, ST_Centroid(l.geometry))
WHERE l.c_dig1 = 9
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

The catalog keeps every extract, one file each:

- `<path>/<coll>.parquet` is the current version. Its URL never changes.
- `<path>/versions/<version>.parquet` is each earlier version. The file never
  changes. The version is the UTC date of the extract.

`collection.json` lists them all. The asset named after the collection is the
current version. Each earlier version is an asset named `version-<version>`
with the role `archive`. Every version asset carries `version`, `created`
(when this catalog extracted the rows), `odp:source_updated` (when the
publisher last edited them), `table:row_count`, and `file:checksum`. Read an
earlier version like any other file, at the `href` of its `version-<version>`
asset.

## Traps worth knowing

Three quirks account for most wrong answers against these collections.

**Land use descriptions are mostly unusable.** Most rows store a bare digit in
`c_dig1desc` rather than a label. Read the numeric code
columns and map them yourself; see `land_use/AGENTS.md`.

**Vacancy ranks are repeating decimals.** The stored values are `0.5`,
`0.6666666700000001`, `0.8333333300000001`, and `1.0`. Comparing with `= 0.67`
silently matches nothing. Use ranges.

**Null geometry exists.** Some parcels have attributes but no geometry, and they sort to the end of the file.

## License

Data is published by the City of Philadelphia under the City of Philadelphia
License, which reserves rights rather than granting them. The terms state the
city "reserves all rights in the database and any data contained therein" and
that use "does not constitute a transfer of, nor does the end user receive, any
title or interest in the database". Data is offered "as is" and without
warranty of any kind.

No SPDX identifier applies, and no explicit redistribution grant accompanies
the datasets. Read the
[city's terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/)
before redistributing or using this data commercially.
