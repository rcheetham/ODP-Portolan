# AGENTS.md — Sanitation Convenience Centers

Guidance for AI agents and LLMs working with this collection.

## Overview

Sites where residents can drop off household trash and recycling.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/sanitation_convenience_centers/sanitation_convenience_centers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `NAME` — the center, such as `Port Richmond`.
- `ADDRESS`, `PHONE` — contact details.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT NAME, ADDRESS, PHONE
FROM read_parquet(getvariable('base') || '/environment/sanitation_convenience_centers/sanitation_convenience_centers.parquet')
ORDER BY 1;
```

## Versions

`sanitation_convenience_centers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/sanitation-convenience-centers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
