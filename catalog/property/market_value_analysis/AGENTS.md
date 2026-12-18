# AGENTS.md — Market Value Assessment (MVA)

Guidance for AI agents and LLMs working with this collection.

## Overview

The Reinvestment Fund’s (TRF) Market Value Analysis (MVAs) is a tool residents and policymakers can use to identify and understand the elements of their local real estate markets. It is an objective, data driven tool built on local administrative data and validated with local experts.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/market_value_analysis/market_value_analysis.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`market_value_analysis.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/market-value-assessment/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
