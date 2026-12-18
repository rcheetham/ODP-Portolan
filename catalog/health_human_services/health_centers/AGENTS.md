# AGENTS.md — Health Centers

Guidance for AI agents and LLMs working with this collection.

## Overview

The location of primary care health centers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/health_centers/health_centers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `name`, `full_address`, `zip` — the center. `zip` is stored as a decimal number. Two centers share one address.
- `organization` — the operator, such as `GPHA` or `PDPH`.
- `phone`, `dental_phone`, `website` — contact details. `dental_phone` is `N/A` on most rows, and some values end with a space.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT organization, count(*) AS centers
FROM read_parquet(getvariable('base') || '/health_human_services/health_centers/health_centers.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`health_centers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/health-centers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
