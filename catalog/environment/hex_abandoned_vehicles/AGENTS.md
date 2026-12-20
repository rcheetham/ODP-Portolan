# AGENTS.md — 311 Abandoned Vehicles by Hex Bins

Guidance for AI agents and LLMs working with this collection.

## Overview

Count of 311 reports for abandoned vehicles aggregated hex bins for visualization for Philly Stat 360. Each hexbin is approximately 659 feet on each side or approximately 0.04 sq miles or 4 city blocks.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/hex_abandoned_vehicles/hex_abandoned_vehicles.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one hexagon of an H3 grid at resolution 9. `grid_id` is the H3 cell id. The count column is the number of events in the cell.

- `grid_id` — unique on every row, such as `892a1340003ffff`.
- `count_` — from `1` to `102`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

## Example queries

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "grid_id"
FROM read_parquet(getvariable('base') || '/environment/hex_abandoned_vehicles/hex_abandoned_vehicles.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`hex_abandoned_vehicles.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/311-abandoned-vehicles-by-hex-bin/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
