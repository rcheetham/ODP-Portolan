# AGENTS.md — Combined Sewer Service Area

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer is dissolved and queried from PWD's internal sewer shed feature class named modelsheds. The polygons in this layer are catchments for sanitary, storm and/or combined sewer flows.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/combined_sewer_service_area/combined_sewer_service_area.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer is one multipolygon. The source calls it a catchment for sanitary, storm and combined sewer flows. `type` is `C`.

## Example queries

Is City Hall in the combined sewer area?

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ST_Contains(geometry, ST_Point(-75.1636, 39.9526)) AS city_hall_inside
FROM read_parquet(getvariable('base') || '/environment/combined_sewer_service_area/combined_sewer_service_area.parquet');
```

## Versions

`combined_sewer_service_area.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/combined-sewer-service-area/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
