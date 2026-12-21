# AGENTS.md — Flood Hazard Zone Layer (Pennsylvania)

Guidance for AI agents and LLMs working with this collection.

## Overview

Flood hazard zones from FEMA's National Flood Hazard Layer, drawn from its Digital Flood Insurance Rate Map database. PASDA publishes this layer for all of Pennsylvania.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/fema_flood_hazard_zones_pa/fema_flood_hazard_zones_pa.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`fema_flood_hazard_zones_pa.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/fema-flood-hazard-zone-layer/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
