# AGENTS.md — ARCHIVED: 2007-2015 Litter Index (2007 to 2014)

Guidance for AI agents and LLMs working with this collection.

## Overview

The datasets below have been archived and will not receive further updates, but remain available for reference. The up-to-date and more comprehensive Litter Index is available here and will be updated annually going forward. This collection mirrors the `Litter_Index_before_2015` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/litter_index_2007_2014/litter_index_2007_2014.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`litter_index_2007_2014.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/archived-2007-2015-litter-index/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
