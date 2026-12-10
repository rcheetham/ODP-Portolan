# AGENTS.md — Census Block Groups (1990)

Guidance for AI agents and LLMs working with this collection.

## Overview

U.S. Census Bureau census block groups for the 1990 decennial census within Philadelphia, for matching census and American Community Survey data to geography. These boundaries can change every ten years when the decennial census is conducted.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/census_block_groups_1990/census_block_groups_1990.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `TRACT` — the tract code, mostly 4 digits such as `"0074"`, but not always padded.
- `BLKGRP` — the block group digit.
- `CTBGRP` — tract and block group together. It is unique per row.
- `TRCT_BG_KE` — a similar key that is **not** unique. Use `CTBGRP`.
- `STATE`, `COUNTY` — stored as doubles, `42.0` and `101.0`.

## Data quality & usage notes

Block groups nest inside the 1990 tracts.

## Example queries

Block groups per 1990 tract:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT TRACT, count(*) AS block_groups
FROM read_parquet(getvariable('base') || '/boundaries/census_block_groups_1990/census_block_groups_1990.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`census_block_groups_1990.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-block-groups/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
