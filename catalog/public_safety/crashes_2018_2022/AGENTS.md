# AGENTS.md — Crashes data (2018 to 2022)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set contains crash data for many years from the Pennsylvania Department of Transportation (Penn DOT). This is a subset of the annual Crash Data compiled and released by Penn DOT for the entire state. This collection mirrors the `collision_crash_2018_2022` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/crashes_2018_2022/crashes_2018_2022.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`crashes_2018_2022.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/crashes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
