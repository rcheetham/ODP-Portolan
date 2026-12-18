# AGENTS.md — OHS Point-in-Time (PIT) Zones

Guidance for AI agents and LLMs working with this collection.

## Overview

Office of Homeless Services (OHS) Point-in-Time (PIT) zones for the Point-in-Time count of the number of people experiencing homelessness.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/ohs_pit_zones/ohs_pit_zones.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one zone of the Office of Homeless Services Point-in-Time count.

- `zone_name` — the zone, such as `6`, `12B` or `SRT`. It is unique.

## Example queries

The zone at City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT zone_name
FROM read_parquet(getvariable('base') || '/health_human_services/ohs_pit_zones/ohs_pit_zones.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`ohs_pit_zones.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ohs-point-in-time-zones/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
