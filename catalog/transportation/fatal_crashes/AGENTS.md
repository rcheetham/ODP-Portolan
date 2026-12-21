# AGENTS.md — Fatal Crashes

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set shows all fatal crashes and their investigative outcomes from PPD's Accident Investigation Unit (AID) from 1/1/19 to the present. The whole dataset gets refreshed nightly.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/fatal_crashes/fatal_crashes.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one person killed in a crash investigated by the Police Accident Investigation Unit. `dc_number` and `dc_key` are the police incident numbers. `investigat` describes the outcome of the investigation.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `year` — such as `2020`, `2024` or `2021`.
- `district` — such as `15`, `25` or `24`.
- `dc_number` — such as `000288`, `026326` or `074067`.
- `date_` — from 2019 to 2026.
- `primary_st` — such as `Broad St.`, `Roosevelt Blvd.` or `Frankford Ave.`.
- `secondary_` — such as `Roosevelt Blvd.`, `Hunting Park Ave.` or `Allegheny Ave.`. Null on some rows.
- `age` — from `0` to `99`.
- `sex` — such as `M`, `F` or `M/M`. `M` is most rows. Null on some rows.
- `crash_type` — 
- `hit_____ru` — such as `No`, `Yes` or `??`. `No` is most rows.
- `veh1` — such as `Auto`, `M/C` or `Motorcycle`. `Auto` is most rows.
- `veh2` — such as `Pedestrian`, `Auto` or `Fixed Object`. Null on some rows.
- `arrest_yes` — such as `No`, `Pending` or `Yes`. `No` is most rows. Null on some rows.
- `investigat` — such as `Active investigation`, `The deceased was the cause of the crash.` or `No arrest. Driver deceased.`. Null on some rows.
- `dc_key` — such as `201903000288`, `202025075910` or `202224026326`. Null on some rows.
- `point_x` — from `-80.5024` to `-74.9613`. Null on some rows.
- `point_y` — from `39.8844` to `42.2243`. Null on some rows.
- `time_of_day__24hrs_` — such as `12/30/1899 10:19:00 PM`, `12/30/1899 10:37:00 PM` or `12/30/1899 10:42:00 PM`. Null on most rows.
- `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.
Some rows have no geometry.

3 points fall outside Philadelphia, as far west as longitude `-80.5`. `time_of_day__24hrs_` carries the date `12/30/1899`, an Excel artefact. Read only the time. `hit_____ru` is `??` on one row.

## Example queries

Rows per `year`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "year", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/fatal_crashes/fatal_crashes.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/fatal_crashes/fatal_crashes.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`fatal_crashes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/fatal-crashes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
