# AGENTS.md — Street Centerlines for Vision Zero High Injury Network 2017

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains a modified version of street centerlines used for spatial analysis to derive the High Injury Network (HIN). This version has been arrived at, using steps described in the methodology for High Injury Network.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/streetcenterline_hin/streetcenterline_hin.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`streetcenterline_hin.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/street-centerlines-for-vision-zero-high-injury-network-2017/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
