# AGENTS.md — Riparian Forest Buffer Assessment (2012)

Guidance for AI agents and LLMs working with this collection.

## Overview

Areas of stream bank sections (including main stem, tributaries and small head water streams) lacking a riparian buffer, or vegetated strip that protects from the impact of adjacent land uses.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/riparian_buffer_assessment_2012/riparian_buffer_assessment_2012.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`riparian_buffer_assessment_2012.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/riparian-buffers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
