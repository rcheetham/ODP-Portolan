# AGENTS.md — Parks and Recreation Program Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Polygon boundaries of PPR's program districts as established by PPR's GIS staff and reviewed, revised, and approved by PPR's executive staff. This collection mirrors the `ppr_prog_districts` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/ppr_prog_districts/ppr_prog_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ppr_prog_district` — the district number as text, `1` to `12`.
- `comments` — `Final` on every row.

## Data quality & usage notes

`ppr_prog_districts_2023` is the newer district set. It has more districts, so the numbers do not match between the two.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ppr_prog_district
FROM read_parquet(getvariable('base') || '/boundaries/ppr_prog_districts/ppr_prog_districts.parquet')
ORDER BY CAST(ppr_prog_district AS INTEGER);
```

## Versions

`ppr_prog_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-program-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
