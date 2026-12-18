# AGENTS.md — Fire Department Facilities

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of Philadelphia Fire Department stations. Data originates from the City of Philadelphia Fire Department.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/fire_dept_facilities/fire_dept_facilities.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one fire department facility.

- `firesta_` — the station number. It is `0` for facilities that are not numbered stations.
- `eng`, `lad`, `bc` — the engine, ladder and battalion chief numbers at the station. `0` means none.
- `med` — the medic unit as text, such as `9B`. Some values are `0` or ` 0`.
- `spcl`, `spcl2`, `spcl3` — special units, such as `SQUAD` or `SNORK`. A single space means none.
- `location` — the street address or intersection.
- `rad` — `N` or `S`.
- `active` — a single space on every row.

## Data quality & usage notes

Trim `med` and treat `0` as no medic unit.

## Example queries

Stations with a ladder company:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT firesta_, eng, lad, location
FROM read_parquet(getvariable('base') || '/public_safety/fire_dept_facilities/fire_dept_facilities.parquet')
WHERE lad > 0
ORDER BY firesta_;
```

## Versions

`fire_dept_facilities.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/fire-department-facilities/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
