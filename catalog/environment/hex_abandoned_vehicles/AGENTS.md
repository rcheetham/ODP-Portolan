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

## Versions

`hex_abandoned_vehicles.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/311-abandoned-vehicles-by-hex-bin/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
