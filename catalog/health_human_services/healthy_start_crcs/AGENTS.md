# AGENTS.md — Healthy Start Community Resource Centers

Guidance for AI agents and LLMs working with this collection.

## Overview

Street location, hours and contact information of PDPH-affiliated HealthyStart Community Resource Centers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/healthy_start_crcs/healthy_start_crcs.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `facility_name`, `address`, `zip`, `phone` — the center.
- `days_open`, `hours` — such as `M, T, W, Th, F` and `9 to 5`, or `By Appointment`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT facility_name, address, days_open, hours
FROM read_parquet(getvariable('base') || '/health_human_services/healthy_start_crcs/healthy_start_crcs.parquet');
```

## Versions

`healthy_start_crcs.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/healthy-start-community-resource-centers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
