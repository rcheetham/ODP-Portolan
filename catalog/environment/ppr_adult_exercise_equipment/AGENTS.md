# AGENTS.md — PPR Adult Exercise Equipment

Guidance for AI agents and LLMs working with this collection.

## Overview

Displays the locations of adult exercise equipment located within or are maintained by Philadelphia Parks and Recreation (PPR).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_adult_exercise_equipment/ppr_adult_exercise_equipment.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one site of adult exercise equipment in a park of Philadelphia Parks and Recreation.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `park_name` — such as `West Fairmount Park`, `William Lanier Park` or `Carroll Park`.
- `date_installed` — from 2010 to 2026. Null on some rows.
- `comments` — such as `Along Martin Luther King Dr` or `Renovated in 2024`. Null on some rows.
- `data_source`, `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

Rows per `comments`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "comments", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/ppr_adult_exercise_equipment/ppr_adult_exercise_equipment.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/ppr_adult_exercise_equipment/ppr_adult_exercise_equipment.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`ppr_adult_exercise_equipment.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-adult-exercise-equipment/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
