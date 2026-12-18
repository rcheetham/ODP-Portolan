# AGENTS.md — City Plan Boundary

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer was developed to aid the Surveys Division in planning, modifying and referencing the streets within a city plan of the City of Philadelphia. Examples include: building new streets, modifying existing streets, or observing current streets.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/city_plan_boundary/city_plan_boundary.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `plan_number` — the City Plan number, such as `71` or `40-S`. `FPARK` appears on two polygons. All other values are unique.

## Data quality & usage notes

Keep `plan_number` as text. Many values carry a suffix such as `-S`.

## Example queries

The City Plan that covers City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT plan_number
FROM read_parquet(getvariable('base') || '/land_use_zoning/city_plan_boundary/city_plan_boundary.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`city_plan_boundary.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/city-plan-boundary/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
