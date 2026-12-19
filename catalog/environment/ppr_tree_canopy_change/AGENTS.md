# AGENTS.md — PPR Tree Canopy

Guidance for AI agents and LLMs working with this collection.

## Overview

2018 data: This dataset was developed as part of an Urban Tree Canopy (UTC) assessment for Philadelphia,Pennsylvania. It shows how tree canopy changed during the period 2008-2018, highlighting trees that were gained or lost during the 10-year period.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_tree_canopy_change/ppr_tree_canopy_change.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`ppr_tree_canopy_change.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-tree-canopy/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
