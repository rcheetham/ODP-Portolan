# AGENTS.md — Philadelphia Traffic Crashes (2019 to 2023)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set contains crash data for many years from the Pennsylvania Department of Transportation (Penn DOT). This is a subset of the annual Crash Data compiled and released by Penn DOT for the entire state. This collection mirrors the `collision_crash_2019_2023` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2019_2023/crashes_2019_2023.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one reportable crash from PennDOT, for a five-year window. Most columns are numeric codes. PennDOT's crash data dictionary defines them.

- `crn` — from `2019000228` to `2024023477`.
- `arrival_tm` — such as `1630`, `1640` or `1700`. Null on some rows.
- `automobile_count` — such as `1`, `0` or `2`.
- `belted_death_count` — one of `0`, `1` or `2`. `0` is most rows.
- `belted_susp_serious_inj_count` — such as `0`, `1` or `2`. `0` is most rows.
- `bicycle_count` — one of `0`, `1` or `2`. `0` is most rows.
- `bicycle_death_count` — one of `0` or `1`. `0` is most rows.
- `bicycle_susp_serious_inj_count` — one of `0` or `1`. `0` is most rows.
- `bus_count` — one of `0`, `1` or `2`. `0` is most rows.
- `chldpas_death_count` — one of `0` or `1`. `0` is most rows.
- `chldpas_susp_serious_inj_count` — one of `0`, `1` or `2`. `0` is most rows.
- `collision_type` — such as `4`, `8` or `1`.
- `comm_veh_count` — such as `0`, `1` or `2`. `0` is most rows.
- `cons_zone_spd_lim` — such as `99`, `25` or `90`. Null on most rows.
- `county` — such as `67`, `46` or `23`. `67` is most rows.
- `crash_month` — such as `10`, `05` or `08`.
- `crash_year` — such as `2019`, `2021` or `2020`.
- `day_of_week` — such as `6`, `7` or `1`.
- `dec_lat` — from `39` to `40.1368`.
- `dec_long` — from `-75.2792` to `-74`.
- `dispatch_tm` — such as `1600`, `1630` or `1700`. Null on some rows.
- `driver_count_16yr` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_count_17yr` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_count_18yr` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_count_19yr` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_count_20yr` — such as `0`, `1` or `2`. `0` is most rows.
- `driver_count_50_64yr` — such as `0`, `1` or `2`. `0` is most rows.
- `driver_count_65_74yr` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_count_75plus` — one of `0`, `1` or `2`. `0` is most rows.
- `est_hrs_closed` — such as `2`, `3` or `1`. Null on most rows.
- `fatal_count` — such as `0`, `1` or `2`. `0` is most rows.
- `heavy_truck_count` — such as `0`, `1` or `2`. `0` is most rows.
- `horse_buggy_count` — one of `0` or `1`. `0` is most rows. Null on some rows.
- `hour_of_day` — such as `17`, `16` or `18`. Null on some rows.
- `illumination` — such as `1`, `3` or `4`. `1` is most rows.
- `injury_count` — from `0` to `22`.
- `intersect_type` — such as `01`, `00` or `02`.
- `intersection_related` — one of `N` or `Y`. `N` is most rows. Null on most rows.
- `lane_closed` — such as `0`, `1` or `2`. `0` is most rows.
- `latitude` — such as `40 00:16.847`, `39 55:01.859` or `40 04:18.214`.
- `ln_close_dir` — such as `2`, `1` or `3`. Null on most rows.
- `location_type` — such as `00`, `07` or `01`. `00` is most rows.
- `longitude` — such as `75 09:07.652`, `75 09:14.704` or `75 14:46.691`.
- `max_severity_level` — such as `3`, `0` or `8`.
- `mcycle_death_count` — one of `0` or `1`. `0` is most rows.
- `mcycle_susp_serious_inj_count` — such as `0`, `1` or `2`. `0` is most rows.
- `motorcycle_count` — one of `0`, `1` or `2`. `0` is most rows.
- `municipality` — from `9202` to `67301`.
- `nonmotr_count` — such as `0`, `1` or `2`. `0` is most rows.
- `nonmotr_death_count` — one of `0`, `1` or `2`. `0` is most rows.
- `nonmotr_susp_serious_inj_count` — such as `0`, `1` or `2`. `0` is most rows.
- `ntfy_hiwy_maint` — one of `N` or `Y`. `N` is most rows.
- `ped_count` — such as `0`, `1` or `2`. `0` is most rows.
- `ped_death_count` — one of `0`, `1` or `2`. `0` is most rows.
- `ped_susp_serious_inj_count` — such as `0`, `1` or `2`. `0` is most rows.
- `person_count` — from `0` to `28`.
- `police_agcy` — such as `67301`, `00000` or `67505`. `67301` is most rows.
- `possible_inj_count` — such as `0`, `1` or `2`. `0` is most rows.
- `rdwy_surf_type_cd` — such as `2`, `1` or `3`. `2` is most rows. Null on most rows.
- `relation_to_road` — such as `1`, `6` or `4`. `1` is most rows.
- `road_condition` — such as `01`, `09` or `99`. `01` is most rows.
- `roadway_cleared` — such as `0100`, `0030` or `0200`. Null on most rows.
- `sch_bus_ind` — one of `N` or `Y`. `N` is most rows. Null on some rows.
- `sch_zone_ind` — one of `N` or `Y`. `N` is most rows. Null on some rows.
- `secondary_crash` — one of `N` or `Y`. `N` is most rows. Null on some rows.
- `small_truck_count` — such as `0`, `1` or `2`. `0` is most rows.
- `spec_juris_cd` — such as `0`, `9` or `8`. `0` is most rows. Null on most rows.
- `susp_minor_inj_count` — such as `0`, `1` or `2`. `0` is most rows.
- `susp_serious_inj_count` — such as `0`, `1` or `2`. `0` is most rows.
- `suv_count` — such as `0`, `1` or `2`. `0` is most rows.
- `tcd_func_cd` — such as `3`, `0` or `9`. `3` is most rows.
- `tcd_type` — such as `0`, `2` or `3`.
- `tfc_detour_ind` — one of `N`, `Y` or `U`. `N` is most rows. Null on most rows.
- `time_of_day` — such as `1600`, `1400` or `1500`. Null on some rows.
- `tot_inj_count` — from `0` to `22`.
- `total_units` — from `1` to `18`.
- `unb_death_count` — such as `0`, `1` or `2`. `0` is most rows.
- `unb_susp_serious_inj_count` — such as `0`, `1` or `2`. `0` is most rows.
- `unbelted_occ_count` — such as `0`, `1` or `2`. `0` is most rows.
- `unk_inj_deg_count` — such as `0`, `1` or `2`. `0` is most rows.
- `unk_inj_per_count` — such as `0`, `1` or `2`. `0` is most rows.
- `urban_rural` — one of `2` or `1`. `2` is most rows.
- `van_count` — such as `0`, `1` or `2`. `0` is most rows.
- `vehicle_count` — from `0` to `18`.
- `weather1` — such as `03`, `07` or `04`. `03` is most rows.
- `weather2` — such as `03`, `04` or `07`. `03` is most rows. Null on some rows.
- `work_zone_ind` — one of `N` or `Y`. `N` is most rows.
- `work_zone_loc` — such as `4`, `8` or `2`. `4` is most rows. Null on most rows.
- `work_zone_type` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `workers_pres` — one of `N`, `Y` or `U`. Null on most rows.
- `wz_close_detour` — one of `N`, `Y` or `U`. `N` is most rows. Null on most rows.
- `wz_flagger` — one of `N`, `U` or `Y`. `N` is most rows. Null on most rows.
- `wz_law_offcr_ind` — one of `N`, `U` or `Y`. `N` is most rows. Null on most rows.
- `wz_ln_closure` — one of `Y`, `N` or `U`. `Y` is most rows. Null on most rows.
- `wz_moving` — one of `N`, `Y` or `U`. `N` is most rows. Null on most rows.
- `wz_other` — one of `N`, `Y` or `U`. `N` is most rows. Null on most rows.
- `wz_shlder_mdn` — one of `N`, `Y` or `U`. `N` is most rows. Null on most rows.
- `wz_workers_inj_killed` — one of `N` or `Y`. `N` is most rows. Null on most rows.
- `aggressive_driving` — one of `0` or `1`. `0` is most rows.
- `alcohol_related` — one of `0` or `1`. `0` is most rows.
- `angle_crash` — one of `0` or `1`. `0` is most rows.
- `atv` — one of `0` or `1`. `0` is most rows.
- `backup_congestion` — one of `0` or `1`. `0` is most rows.
- `backup_nonrecurring` — one of `0` or `1`. `0` is most rows.
- `backup_prior` — one of `0` or `1`. `0` is most rows.
- `bicycle` — one of `0` or `1`. `0` is most rows.
- `cell_phone` — one of `0` or `1`. `0` is most rows.
- `child_passenger` — one of `0` or `1`. `0` is most rows.
- `comm_vehicle` — one of `0` or `1`. `0` is most rows.
- `core_network` — one of `0` or `1`. `0` is most rows.
- `cross_median` — one of `0` or `1`. `0` is most rows.
- `curve_dvr_error` — one of `0` or `1`. `0` is most rows.
- `curved_road` — one of `0` or `1`. `0` is most rows.
- `deer_related` — one of `0` or `1`. `0` is most rows.
- `distracted` — one of `0` or `1`. `0` is most rows.
- `drinking_driver` — one of `0` or `1`. `0` is most rows.
- `driver_16yr` — one of `0` or `1`. `0` is most rows.
- `driver_17yr` — one of `0` or `1`. `0` is most rows.
- `driver_18yr` — one of `0` or `1`. `0` is most rows.
- `driver_19yr` — one of `0` or `1`. `0` is most rows.
- `driver_20yr` — one of `0` or `1`. `0` is most rows.
- `driver_50_64yr` — one of `0` or `1`. `0` is most rows.
- `driver_65_74yr` — one of `0` or `1`. `0` is most rows.
- `driver_75plus` — one of `0` or `1`. `0` is most rows.
- `drugged_driver` — one of `0` or `1`. `0` is most rows.
- `drug_related` — one of `0` or `1`. `0` is most rows.
- `fatal` — one of `0` or `1`. `0` is most rows.
- `fatal_or_susp_serious_inj` — one of `0` or `1`. `0` is most rows.
- `fatigue_asleep` — one of `0` or `1`. `0` is most rows.
- `fire_in_vehicle` — one of `0` or `1`. `0` is most rows.
- `hazardous_truck` — one of `0` or `1`. `0` is most rows.
- `hit_barrier` — one of `0` or `1`. `0` is most rows.
- `hit_bridge` — one of `0` or `1`. `0` is most rows.
- `hit_deer` — one of `0` or `1`. `0` is most rows.
- `hit_embankment` — one of `0` or `1`. `0` is most rows.
- `hit_fixed_object` — one of `0` or `1`. `0` is most rows.
- `hit_gdrail` — one of `0` or `1`. `0` is most rows.
- `hit_gdrail_end` — one of `0` or `1`. `0` is most rows.
- `hit_parked_vehicle` — one of `0` or `1`. `0` is most rows.
- `hit_pole` — one of `0` or `1`. `0` is most rows.
- `hit_tree_shrub` — one of `0` or `1`. `0` is most rows.
- `horse_buggy` — one of `0` or `1`. `0` is most rows. Null on some rows.
- `ho_oppdir_sdswp` — one of `0` or `1`. `0` is most rows.
- `hvy_truck_related` — one of `0` or `1`. `0` is most rows.
- `icy_road` — one of `0` or `1`. `0` is most rows.
- `illegal_drug_related` — one of `0` or `1`. `0` is most rows.
- `illumination_dark` — one of `0` or `1`. `0` is most rows.
- `impaired_driver` — one of `0` or `1`. `0` is most rows.
- `injury` — one of `1` or `0`. `1` is most rows.
- `injury_or_fatal` — one of `1` or `0`. `1` is most rows.
- `intersection` — one of `1` or `0`. `1` is most rows.
- `lane_departure` — one of `0` or `1`. `0` is most rows.
- `left_turn` — one of `0` or `1`. `0` is most rows.
- `limit_70mph` — `0` on every row that has a value. Null on some rows.
- `local_road` — one of `1` or `0`. `1` is most rows.
- `local_road_only` — one of `0` or `1`. `0` is most rows.
- `marijuana_drugged_driver` — one of `0` or `1`. `0` is most rows.
- `marijuana_related` — one of `0` or `1`. `0` is most rows.
- `mature_driver` — one of `0` or `1`. `0` is most rows.
- `mc_drinking_driver` — one of `0` or `1`. `0` is most rows.
- `motorcycle` — one of `0` or `1`. `0` is most rows.
- `multiple_vehicle` — one of `1` or `0`. `1` is most rows.
- `nhtsa_agg_driving` — one of `0` or `1`. `0` is most rows.
- `non_intersection` — one of `0` or `1`. `0` is most rows.
- `no_clearance` — one of `0` or `1`. `0` is most rows.
- `opioid_related` — one of `0` or `1`. `0` is most rows.
- `overturned` — one of `0` or `1`. `0` is most rows.
- `pedestrian` — one of `0` or `1`. `0` is most rows.
- `phantom_vehicle` — one of `0` or `1`. `0` is most rows.
- `possible_injury` — one of `0` or `1`. `0` is most rows.
- `property_damage_only` — one of `0` or `1`. `0` is most rows.
- `psp_reported` — one of `0` or `1`. `0` is most rows.
- `ramp` — one of `0` or `1`. `0` is most rows.
- `ramp_terminal` — one of `0` or `1`. `0` is most rows.
- `rear_end` — one of `0` or `1`. `0` is most rows.
- `roundabout` — one of `0` or `1`. `0` is most rows.
- `running_red_lt` — one of `0` or `1`. `0` is most rows.
- `running_stop_sign` — one of `0` or `1`. `0` is most rows.
- `rural` — one of `0` or `1`. `0` is most rows.
- `school_bus` — one of `0` or `1`. `0` is most rows.
- `school_bus_unit` — one of `0` or `1`. `0` is most rows.
- `school_zone` — one of `0` or `1`. `0` is most rows.
- `shldr_related` — one of `0` or `1`. `0` is most rows.
- `signalized_int` — one of `0` or `1`. `0` is most rows.
- `single_vehicle` — one of `0` or `1`. `0` is most rows.
- `snow_slush_road` — one of `0` or `1`. `0` is most rows.
- `speed_change_lane` — one of `0` or `1`. `0` is most rows.
- `speeding` — one of `0` or `1`. `0` is most rows.
- `speeding_related` — one of `0` or `1`. `0` is most rows.
- `state_road` — one of `1` or `0`. `1` is most rows.
- `stop_controlled_int` — one of `0` or `1`. `0` is most rows.
- `sudden_deer` — one of `0` or `1`. `0` is most rows.
- `suspected_minor_injury` — one of `0` or `1`. `0` is most rows.
- `suspected_serious_injury` — one of `0` or `1`. `0` is most rows.
- `sv_run_off_rd` — one of `0` or `1`. `0` is most rows.
- `tailgating` — one of `0` or `1`. `0` is most rows.
- `train` — one of `0` or `1`. `0` is most rows.
- `train_trolley` — one of `0` or `1`. `0` is most rows.
- `trolley` — one of `0` or `1`. `0` is most rows.
- `unbelted` — one of `0` or `1`. `0` is most rows.
- `underage_drnk_drv` — one of `0` or `1`. `0` is most rows.
- `unlicensed` — one of `0` or `1`. `0` is most rows.
- `unsignalized_int` — one of `0` or `1`. `0` is most rows.
- `urban` — one of `1` or `0`. `1` is most rows.
- `vehicle_failure` — one of `0` or `1`. `0` is most rows.
- `vehicle_towed` — one of `1` or `0`. `1` is most rows.
- `vulnerable_road_user` — one of `0` or `1`. `0` is most rows.
- `vulnerable_road_user_fatal` — one of `0` or `1`. `0` is most rows.
- `wet_road` — one of `0` or `1`. `0` is most rows.
- `work_zone` — one of `0` or `1`. `0` is most rows.
- `young_driver` — one of `0` or `1`. `0` is most rows.
- `district`, `interstate`, `limit_65mph`, `other_freeway`, `ramp_segment`, `snowmobile`, `turnpike` — each holds one value on every row, so they carry no information.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

The windows overlap. A crash appears in every collection whose years include it, so do not stack two collections. The rows cover more than one county. Filter on the county code to keep Philadelphia. Codes such as `99` and `9999` mean unknown.

## Example queries

Rows per `location_type`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "location_type", count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/crashes_2019_2023/crashes_2019_2023.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/crashes_2019_2023/crashes_2019_2023.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`crashes_2019_2023.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/crashes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
