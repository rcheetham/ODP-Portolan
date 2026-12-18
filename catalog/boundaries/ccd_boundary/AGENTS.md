# AGENTS.md — Center City District Boundary

Guidance for AI agents and LLMs working with this collection.

## Overview

Center City District encompasses 120 blocks and more than 4500 individual properties. The mission is to keep Center City clean, safe, and fun.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/ccd_boundary/ccd_boundary.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `NAME` — always `Center City District`. The layer holds one polygon.
- `SHAPE_STAREA__`, `SHAPE_STLENGTH__` — area and perimeter from the publisher's projected data, in square feet and feet.

## Data quality & usage notes

The City also publishes `ccd_police`, the area that the district's police patrol. The two polygons differ, so pick the one that fits the question.

## Example queries

Properties inside the Center City District:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS properties
FROM read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') p,
     read_parquet(getvariable('base') || '/boundaries/ccd_boundary/ccd_boundary.parquet') c
WHERE ST_Intersects(p.geometry, c.geometry);
```

## Versions

`ccd_boundary.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/center-city-district-boundary-business-improvement-district/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
