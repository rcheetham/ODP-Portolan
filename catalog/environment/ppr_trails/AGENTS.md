# AGENTS.md — Parks and Recreation (PPR) Trails

Guidance for AI agents and LLMs working with this collection.

## Overview

Linear representation of Philadelphia Parks and Recreation (PPR) trails. Not designed for networking.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_trails/ppr_trails.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one trail segment in a park.

- `trail_name` — such as `Minor Trail` or `Pennypack Trail`. `Minor Trail` is on most rows.
- `trail_system` — such as `WISSAHICKON` or `PENNYPACK`.
- `trail_type` — `MAJOR`, `MINOR`, `CONNECTOR` or one other value.
- `trail_surface` — `HARD` or `SOFT`.
- `trail_status` — `EXISTING` or `ON_STREET`.
- `bike_access`, `horse_access`, `pedestrian_access` — `Y` or `N`.
- `circuit_trail`, `ecg_trail`, `srt_trail`, `drg_trail`, `nmt911_trail` — `Y` for segments on each named trail network.
- `miles` — the segment length.
- `alias`, `label`, `comments`, `trail_restrictions` — mostly null or empty. Some hold `<Null>`.
- `trail_id` — null on every row.

## Example queries

Miles by trail system and surface:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT trail_system, trail_surface, round(sum(miles), 1) AS miles
FROM read_parquet(getvariable('base') || '/environment/ppr_trails/ppr_trails.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC LIMIT 10;
```

## Versions

`ppr_trails.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-trails/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
