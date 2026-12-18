# AGENTS.md — Planning Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

To illustrate the outlines of the 18 Districts for Philadelphia2035 District Plans.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/planning_districts/planning_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `dist_name` — the planning district, such as `Upper North` or `West Park`. It is unique.
- `abbrev` — a short code, such as `CTR` or `LFNE`.

## Data quality & usage notes

`commercial_corridors.p_dist` uses the same names for some districts and short forms for others, such as `Lower NW` and `Upper Far NE`. A text join misses those corridors. Use a spatial join.

## Example queries

Commercial corridors in each planning district:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.dist_name, count(*) AS corridors
FROM read_parquet(getvariable('base') || '/boundaries/planning_districts/planning_districts.parquet') d
JOIN read_parquet(getvariable('base') || '/economy/commercial_corridors/commercial_corridors.parquet') c
  ON ST_Contains(d.geometry, ST_PointOnSurface(c.geometry))
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`planning_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/planning-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
