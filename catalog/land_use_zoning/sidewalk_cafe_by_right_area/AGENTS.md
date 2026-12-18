# AGENTS.md — Sidewalk Cafe By-Right Area

Guidance for AI agents and LLMs working with this collection.

## Overview

A 'by-right' sidewalk cafe area refers to a designated, compliant outdoor dining space on a public sidewalk that a restaurant operator may utilize upon obtaining a license, without needing special, discretionary approval from City Council.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/sidewalk_cafe_by_right_area/sidewalk_cafe_by_right_area.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer is one multipolygon. It has no attributes besides the geometry.

## Example queries

Is a point inside the area?

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ST_Contains(geometry, ST_Point(-75.1636, 39.9526)) AS city_hall_inside
FROM read_parquet(getvariable('base') || '/land_use_zoning/sidewalk_cafe_by_right_area/sidewalk_cafe_by_right_area.parquet');
```

## Versions

`sidewalk_cafe_by_right_area.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/streets-sidewalk-cafe-by-right-area/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
