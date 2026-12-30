# AGENTS.md — Philadelphia Traffic Crashes (2018 to 2022)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set contains crash data for many years from the Pennsylvania Department of Transportation (Penn DOT). This is a subset of the annual Crash Data compiled and released by Penn DOT for the entire state. This collection mirrors the `collision_crash_2018_2022` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2018_2022/crashes_2018_2022.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one reportable crash from PennDOT, for a five-year window. Most columns are numeric codes. PennDOT's crash data dictionary defines them.

- `arrival_tm` — from `0` to `9999`.
- `automobile` — such as `1`, `0` or `2`.
- `belted_dea` — one of `0`, `1` or `2`. `0` is most rows.
- `belted_sus` — such as `0`, `1` or `2`. `0` is most rows.
- `bicycle_co` — one of `0`, `1` or `2`. `0` is most rows.
- `bicycle_de` — one of `0` or `1`. `0` is most rows.
- `bicycle_su` — one of `0` or `1`. `0` is most rows.
- `bus_count` — one of `0`, `1` or `2`. `0` is most rows.
- `chldpas_de` — one of `0` or `1`. `0` is most rows.
- `chldpas_su` — one of `0`, `1` or `2`. `0` is most rows.
- `collision_` — such as `4`, `1` or `8`.
- `comm_veh_c` — such as `0`, `1` or `2`. `0` is most rows.
- `cons_zone_` — such as `99` or `25`.
- `crash_mont` — such as `10`, `5` or `8`.
- `crash_year` — such as `2019`, `2018` or `2021`.
- `crn` — from `2018000618` to `2023054502`.
- `day_of_wee` — such as `6`, `7` or `1`.
- `dec_lat` — from `39` to `40.1349`.
- `dec_long` — from `-75.2769` to `-74`.
- `dispatch_t` — from `0` to `9999`.
- `driver_cou` — one of `0` or `1`. `0` is most rows.
- `driver_c_1` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_c_2` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_c_3` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_c_4` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_c_5` — such as `0`, `1` or `2`. `0` is most rows.
- `driver_c_6` — one of `0`, `1` or `2`. `0` is most rows.
- `driver_c_7` — one of `0`, `1` or `2`. `0` is most rows.
- `est_hrs_cl` — such as `999` or `2`.
- `fatal_coun` — such as `0`, `1` or `2`. `0` is most rows.
- `heavy_truc` — such as `0`, `1` or `2`. `0` is most rows.
- `horse_bugg` — one of `0` or `1`. `0` is most rows.
- `hour_of_da` — from `0` to `99`.
- `illuminati` — such as `1`, `3` or `4`. `1` is most rows.
- `injury_cou` — from `0` to `22`.
- `intersect_` — from `0` to `13`.
- `lane_close` — such as `0`, `1` or `2`. `0` is most rows.
- `latitude` — such as `40 00:16.847`, `39 54:14.563` or `39 57:27.432`.
- `ln_close_d` — such as `1` or `2`.
- `location_t` — such as `0`, `7` or `1`. `0` is most rows.
- `longitude` — such as `75 09:07.652`, `75 08:44.473` or `75 14:24.409`.
- `max_severi` — such as `3`, `0` or `8`.
- `mcycle_dea` — one of `0` or `1`. `0` is most rows.
- `mcycle_sus` — such as `0`, `1` or `2`. `0` is most rows.
- `motorcycle` — one of `0`, `1` or `2`. `0` is most rows.
- `nonmotr_co` — such as `0`, `1` or `2`. `0` is most rows.
- `nonmotr_de` — one of `0`, `1` or `2`. `0` is most rows.
- `nonmotr_su` — such as `0`, `1` or `2`. `0` is most rows.
- `ntfy_hiwy_` — such as `N` or `Y`. `N` is most rows.
- `ped_count` — such as `0`, `1` or `2`. `0` is most rows.
- `ped_death_` — one of `0`, `1` or `2`. `0` is most rows.
- `ped_susp_s` — such as `0`, `1` or `2`. `0` is most rows.
- `person_cou` — from `0` to `28`.
- `police_agc` — such as `67301`, `00000` or `67505`. `67301` is most rows.
- `possible_i` — from `0` to `15`.
- `rdwy_surf_` — such as `2` or `1`.
- `relation_t` — such as `1`, `6` or `4`. `1` is most rows.
- `road_condi` — such as `1`, `9` or `99`. `1` is most rows.
- `sch_bus_in` — such as `N` or `Y`. `N` is most rows.
- `sch_zone_i` — such as `N` or `Y`. `N` is most rows.
- `small_truc` — such as `0`, `1` or `2`. `0` is most rows.
- `spec_juris` — such as `0` or `9`.
- `susp_minor` — such as `0`, `1` or `2`. `0` is most rows.
- `susp_serio` — such as `0`, `1` or `2`. `0` is most rows.
- `suv_count` — such as `0`, `1` or `2`. `0` is most rows.
- `tcd_func_c` — such as `3`, `0` or `9`. `3` is most rows.
- `tcd_type` — such as `0`, `2` or `3`.
- `tfc_detour` — such as `N` or `Y`.
- `time_of_da` — from `0` to `9999`.
- `tot_inj_co` — from `0` to `22`.
- `total_unit` — from `1` to `18`.
- `unb_death_` — such as `0`, `1` or `2`. `0` is most rows.
- `unb_susp_s` — such as `0`, `1` or `2`. `0` is most rows.
- `unbelted_o` — such as `0`, `1` or `2`. `0` is most rows.
- `unk_inj_de` — such as `0`, `1` or `2`. `0` is most rows.
- `unk_inj_pe` — such as `0`, `1` or `2`. `0` is most rows.
- `urban_rura` — one of `3` or `4`. `3` is most rows.
- `van_count` — such as `0`, `1` or `2`. `0` is most rows.
- `vehicle_co` — from `0` to `18`.
- `work_zone_` — one of `N` or `Y`. `N` is most rows.
- `work_zone1` — such as `4` or `8`.
- `work_zon_1` — such as `1` or `2`.
- `workers_pr` — such as `N` or `Y`.
- `wz_close_d` — such as `N` or `Y`.
- `wz_flagger` — such as `N` or `U`.
- `wz_law_off` — such as `N` or `U`.
- `wz_ln_clos` — such as `Y` or `N`.
- `wz_moving` — such as `N` or `U`.
- `wz_other` — such as `N` or `Y`.
- `wz_shlder_` — such as `N` or `Y`.
- `roadway_cl` — from `0` to `9999`.
- `weather1` — such as `3`, `99` or `7`. `3` is most rows.
- `weather2` — such as `3` or `99`.
- `year_count` — such as `2019-67`, `2018-67` or `2021-67`.
- `intersecti` — such as `UNK` or `N`.
- `secondary_` — such as `N` or `UNK`.
- `urban_area` — one of `99` or `3`. `99` is most rows.
- `wz_workers` — such as `UNK` or `N`. `UNK` is most rows.
- `aggressive` — one of `0` or `1`. `0` is most rows.
- `alcohol_re` — one of `0` or `1`. `0` is most rows.
- `angle_cras` — one of `0` or `1`. `0` is most rows.
- `atv` — one of `0` or `1`. `0` is most rows.
- `backup_con` — one of `0` or `1`. `0` is most rows.
- `backup_non` — one of `0` or `1`. `0` is most rows.
- `backup_pri` — one of `0` or `1`. `0` is most rows.
- `bicycle` — one of `0` or `1`. `0` is most rows.
- `cell_phone` — one of `0` or `1`. `0` is most rows.
- `comm_vehic` — one of `0` or `1`. `0` is most rows.
- `core_netwo` — one of `0` or `1`. `0` is most rows.
- `cross_medi` — one of `0` or `1`. `0` is most rows.
- `curved_roa` — one of `0` or `1`. `0` is most rows.
- `curve_dvr_` — one of `0` or `1`. `0` is most rows.
- `deer_relat` — one of `0` or `1`. `0` is most rows.
- `distracted` — one of `0` or `1`. `0` is most rows.
- `drinking_d` — one of `0` or `1`. `0` is most rows.
- `driver_16y` — one of `0` or `1`. `0` is most rows.
- `driver_17y` — one of `0` or `1`. `0` is most rows.
- `driver_18y` — one of `0` or `1`. `0` is most rows.
- `driver_19y` — one of `0` or `1`. `0` is most rows.
- `driver_20y` — one of `0` or `1`. `0` is most rows.
- `driver_50_` — one of `0` or `1`. `0` is most rows.
- `driver_65_` — one of `0` or `1`. `0` is most rows.
- `driver_75p` — one of `0` or `1`. `0` is most rows.
- `drugged_dr` — one of `0` or `1`. `0` is most rows.
- `drug_relat` — one of `0` or `1`. `0` is most rows.
- `fatal` — one of `0` or `1`. `0` is most rows.
- `fatal_or_s` — one of `0` or `1`. `0` is most rows.
- `fatigue_as` — one of `0` or `1`. `0` is most rows.
- `fire_in_ve` — one of `0` or `1`. `0` is most rows.
- `hazardous_` — one of `0` or `1`. `0` is most rows.
- `hit_barrie` — one of `0` or `1`. `0` is most rows.
- `hit_bridge` — one of `0` or `1`. `0` is most rows.
- `hit_deer` — one of `0` or `1`. `0` is most rows.
- `hit_embank` — one of `0` or `1`. `0` is most rows.
- `hit_fixed_` — one of `0` or `1`. `0` is most rows.
- `hit_gdrail` — one of `0` or `1`. `0` is most rows.
- `hit_gdra_1` — one of `0` or `1`. `0` is most rows.
- `hit_parked` — one of `0` or `1`. `0` is most rows.
- `hit_pole` — one of `0` or `1`. `0` is most rows.
- `hit_tree_s` — one of `0` or `1`. `0` is most rows.
- `horse_bu_1` — one of `0` or `1`. `0` is most rows.
- `ho_oppdir_` — one of `0` or `1`. `0` is most rows.
- `hvy_truck_` — one of `0` or `1`. `0` is most rows.
- `icy_road` — one of `0` or `1`. `0` is most rows.
- `illegal_dr` — one of `0` or `1`. `0` is most rows.
- `illumina_1` — one of `0` or `1`. `0` is most rows.
- `impaired_d` — one of `0` or `1`. `0` is most rows.
- `injury` — one of `1` or `0`. `1` is most rows.
- `injury_or_` — one of `1` or `0`. `1` is most rows.
- `intersec_1` — one of `1` or `0`. `1` is most rows.
- `lane_depar` — one of `0` or `1`. `0` is most rows.
- `left_turn` — one of `0` or `1`. `0` is most rows.
- `local_road` — one of `1` or `0`. `1` is most rows.
- `local_ro_1` — one of `0` or `1`. `0` is most rows.
- `mc_drinkin` — one of `0` or `1`. `0` is most rows.
- `motorcyc_1` — one of `0` or `1`. `0` is most rows.
- `multiple_v` — one of `1` or `0`. `1` is most rows.
- `nhtsa_agg_` — one of `0` or `1`. `0` is most rows.
- `non_inters` — one of `0` or `1`. `0` is most rows.
- `no_clearan` — one of `0` or `1`. `0` is most rows.
- `opioid_rel` — one of `0` or `1`. `0` is most rows.
- `overturned` — one of `0` or `1`. `0` is most rows.
- `pedestrian` — one of `0` or `1`. `0` is most rows.
- `phantom_ve` — one of `0` or `1`. `0` is most rows.
- `possible_1` — one of `0` or `1`. `0` is most rows.
- `property_d` — one of `0` or `1`. `0` is most rows.
- `psp_report` — one of `0` or `1`. `0` is most rows.
- `rear_end` — one of `0` or `1`. `0` is most rows.
- `running_re` — one of `0` or `1`. `0` is most rows.
- `running_st` — one of `0` or `1`. `0` is most rows.
- `school_bus` — one of `0` or `1`. `0` is most rows.
- `school_zon` — one of `0` or `1`. `0` is most rows.
- `shldr_rela` — one of `0` or `1`. `0` is most rows.
- `signalized` — one of `0` or `1`. `0` is most rows.
- `single_veh` — one of `0` or `1`. `0` is most rows.
- `snow_slush` — one of `0` or `1`. `0` is most rows.
- `speeding` — one of `0` or `1`. `0` is most rows.
- `speeding_r` — one of `0` or `1`. `0` is most rows.
- `state_road` — one of `1` or `0`. `1` is most rows.
- `stop_contr` — one of `0` or `1`. `0` is most rows.
- `sudden_dee` — one of `0` or `1`. `0` is most rows.
- `suspected_` — one of `0` or `1`. `0` is most rows.
- `suspected1` — one of `0` or `1`. `0` is most rows.
- `sv_run_off` — one of `0` or `1`. `0` is most rows.
- `tailgating` — one of `0` or `1`. `0` is most rows.
- `train` — one of `0` or `1`. `0` is most rows.
- `train_trol` — one of `0` or `1`. `0` is most rows.
- `trolley` — one of `0` or `1`. `0` is most rows.
- `unbelted` — one of `0` or `1`. `0` is most rows.
- `underage_d` — one of `0` or `1`. `0` is most rows.
- `unlicensed` — one of `0` or `1`. `0` is most rows.
- `unsignaliz` — one of `0` or `1`. `0` is most rows.
- `vehicle_fa` — one of `0` or `1`. `0` is most rows.
- `vehicle_to` — one of `1` or `0`. `1` is most rows.
- `wet_road` — one of `0` or `1`. `0` is most rows.
- `work_zone` — one of `0` or `1`. `0` is most rows.
- `child_pass` — one of `0`, `999` or `1`. `0` is most rows.
- `marijuana_` — one of `999`, `0` or `1`. `999` is most rows.
- `marijuana1` — one of `999`, `0` or `1`. `999` is most rows.
- `mature_dri` — one of `0`, `999` or `1`. `0` is most rows.
- `ramp` — one of `0`, `999` or `1`. `0` is most rows.
- `ramp_segme` — one of `999` or `0`. `999` is most rows.
- `ramp_termi` — one of `999`, `0` or `1`. `999` is most rows.
- `school_b_1` — one of `999`, `0` or `1`. `999` is most rows.
- `speed_chan` — one of `999`, `0` or `1`. `999` is most rows.
- `vulnerable` — one of `999`, `0` or `1`. `999` is most rows.
- `vulnerab_1` — one of `999`, `0` or `1`. `999` is most rows.
- `young_driv` — one of `0`, `999` or `1`. `0` is most rows.
- `district`, `municipali`, `interstate`, `limit_65mp`, `limit_70mp`, `other_free`, `rural`, `snowmobile`, `turnpike`, `urban` — each holds one value on every row, so they carry no information.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

The windows overlap. A crash appears in every collection whose years include it, so do not stack two collections. The rows cover more than one county. Filter on the county code to keep Philadelphia. Codes such as `99` and `9999` mean unknown.

## Example queries

Rows per `ln_close_d`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "ln_close_d", count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/crashes_2018_2022/crashes_2018_2022.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/crashes_2018_2022/crashes_2018_2022.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`crashes_2018_2022.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/crashes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
