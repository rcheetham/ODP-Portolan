# AGENTS.md — Sanitation Areas

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes the boundaries for city sanitation areas (which are aggregations of Sanitation Districts).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/sanitation_areas/sanitation_areas.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `sanarea` — the sanitation area number, 1 to 6. It is unique.

## Data quality & usage notes

`sanitation_districts` divides these areas into smaller districts.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT sanarea, ST_Area(geometry) AS area_deg2
FROM read_parquet(getvariable('base') || '/boundaries/sanitation_areas/sanitation_areas.parquet')
ORDER BY 1;
```

## Versions

`sanitation_areas.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/sanitation-areas/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
