# AGENTS.md — Parks and Recreation Program Districts (2023)

Guidance for AI agents and LLMs working with this collection.

## Overview

Polygon boundaries of PPR's program districts as established by PPR's GIS staff and reviewed, revised, and approved by PPR's executive staff. This collection mirrors the `PPR_Prog_Districts_2023` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/ppr_prog_districts_2023/ppr_prog_districts_2023.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `PPR_PROG_DISTRICT` — the district number as text, `1` to `15`.
- `COMMENTS` — always null.

## Data quality & usage notes

This is the newer program district set. `ppr_prog_districts` is the older one, and its numbers do not match.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT PPR_PROG_DISTRICT
FROM read_parquet(getvariable('base') || '/boundaries/ppr_prog_districts_2023/ppr_prog_districts_2023.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1635, 39.9526));
```

## Versions

`ppr_prog_districts_2023.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-program-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
