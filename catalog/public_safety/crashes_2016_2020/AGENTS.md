# AGENTS.md — Philadelphia Traffic Crashes (2016 to 2020)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set contains crash data for many years from the Pennsylvania Department of Transportation (Penn DOT). This is a subset of the annual Crash Data compiled and released by Penn DOT for the entire state. This collection mirrors the `COLLISION_CRASH_2016_2020` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2016_2020/crashes_2016_2020.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one reportable crash from PennDOT, for a five-year window. Most columns are numeric codes. PennDOT's crash data dictionary defines them.

- `CRN` — unique on every row, such as `2016000226`.
- `DISTRICT` — such as `6`, `5` or `9`. `6` is most rows.
- `COUNTY` — such as `67`, `46` or `23`. `67` is most rows.
- `MUNICIPALI` — from `6236` to `67301`.
- `CRASH_YEAR` — such as `2016`, `2019` or `2017`.
- `CRASH_MONT` — such as `5`, `10` or `8`.
- `DAY_OF_WEE` — such as `6`, `7` or `1`.
- `TIME_OF_DA` — from `0` to `9999`.
- `HOUR_OF_DA` — from `0` to `99`.
- `ILLUMINATI` — such as `1`, `3` or `4`. `1` is most rows.
- `WEATHER` — such as `1`, `0` or `2`. `1` is most rows.
- `ROAD_CONDI` — from `0` to `99`.
- `COLLISION_` — such as `4`, `1` or `8`.
- `RELATION_T` — such as `1`, `6` or `4`. `1` is most rows.
- `INTERSECT_` — such as `1`, `0` or `2`.
- `TCD_TYPE` — such as `0`, `2` or `3`.
- `LOCATION_T` — such as `0`, `7` or `2`. `0` is most rows.
- `URBAN_RURA` — one of `3` or `1`. `3` is most rows.
- `FATAL_COUN` — such as `0`, `1` or `2`. `0` is most rows.
- `INJURY_COU` — from `0` to `43`.
- `PERSON_COU` — from `0` to `45`.
- `TOTAL_UNIT` — from `1` to `13`.
- `LATITUDE` — such as `40 03:57.202`, `39 54:14.563` or `40 05:40.718`.
- `LONGITUDE` — such as `75 10:35.464`, `75 14:24.409` or `75 00:54.707`.
- `TCD_FUNC_C` — such as `3`, `0` or `9`. `3` is most rows.
- `VEHICLE_CO` — from `0` to `13`.
- `AUTOMOBILE` — such as `1`, `0` or `2`.
- `MOTORCYCLE` — one of `0`, `1` or `2`. `0` is most rows.
- `BUS_COUNT` — one of `0`, `1` or `2`. `0` is most rows.
- `SMALL_TRUC` — such as `0`, `1` or `2`. `0` is most rows.
- `HEAVY_TRUC` — such as `0`, `1` or `2`. `0` is most rows.
- `SUV_COUNT` — such as `0`, `1` or `2`. `0` is most rows.
- `VAN_COUNT` — such as `0`, `1` or `2`. `0` is most rows.
- `BICYCLE_CO` — one of `0`, `1` or `2`. `0` is most rows.
- `SUSP_SERIO` — such as `0`, `1` or `2`. `0` is most rows.
- `SUSP_MINOR` — such as `0`, `1` or `2`. `0` is most rows.
- `POSSIBLE_I` — such as `0`, `1` or `2`. `0` is most rows.
- `TOT_INJ_CO` — from `0` to `43`.
- `UNK_INJ_DE` — from `0` to `22`.
- `UNK_INJ_PE` — from `0` to `28`.
- `DRIVER_COU` — one of `0`, `1` or `2`. `0` is most rows.
- `DRIVER_C_1` — one of `0`, `1` or `2`. `0` is most rows.
- `DRIVER_C_2` — one of `0`, `1` or `2`. `0` is most rows.
- `DRIVER_C_3` — one of `0`, `1` or `2`. `0` is most rows.
- `DRIVER_C_4` — one of `0`, `1` or `2`. `0` is most rows.
- `DRIVER_C_5` — such as `0`, `1` or `2`. `0` is most rows.
- `DRIVER_C_6` — one of `0`, `1` or `2`. `0` is most rows.
- `DRIVER_C_7` — one of `0`, `1` or `2`. `0` is most rows.
- `UNBELTED_O` — such as `0`, `1` or `2`. `0` is most rows.
- `UNB_DEATH_` — such as `0`, `1` or `2`. `0` is most rows.
- `BELTED_DEA` — one of `0`, `1` or `2`. `0` is most rows.
- `MCYCLE_DEA` — one of `0`, `1` or `2`. `0` is most rows.
- `MCYCLE_SUS` — one of `0`, `1` or `2`. `0` is most rows.
- `BICYCLE_DE` — one of `0` or `1`. `0` is most rows.
- `BICYCLE_SU` — one of `0` or `1`. `0` is most rows.
- `PED_COUNT` — such as `0`, `1` or `2`. `0` is most rows.
- `PED_DEATH_` — one of `0`, `1` or `2`. `0` is most rows.
- `PED_SUSP_S` — such as `0`, `1` or `2`. `0` is most rows.
- `MAX_SEVERI` — such as `4`, `0` or `8`.
- `COMM_VEH_C` — such as `0`, `1` or `2`. `0` is most rows.
- `DEC_LAT` — from `39.8756` to `40.1357`.
- `DEC_LONG` — from `-75.2805` to `-74.9576`.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

The windows overlap. A crash appears in every collection whose years include it, so do not stack two collections. The rows cover more than one county. Filter on the county code to keep Philadelphia. Codes such as `99` and `9999` mean unknown.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/crashes_2016_2020/crashes_2016_2020.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`crashes_2016_2020.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/crashes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
