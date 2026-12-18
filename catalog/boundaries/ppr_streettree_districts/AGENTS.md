# AGENTS.md — Parks and Recreation Street Tree Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Polygon boundaries of PPR's Urban Forestry Street Tree district boundaries.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/ppr_streettree_districts/ppr_streettree_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ppr_st_tree_district` — the district number as text, `1` to `5`.
- `comments` — always null.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ppr_st_tree_district
FROM read_parquet(getvariable('base') || '/boundaries/ppr_streettree_districts/ppr_streettree_districts.parquet')
ORDER BY 1;
```

## Versions

`ppr_streettree_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-street-tree-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
