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
