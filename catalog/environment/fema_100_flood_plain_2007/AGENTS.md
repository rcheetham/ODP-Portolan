# AGENTS.md — FEMA Flood Plain (100-year, 2007)

Guidance for AI agents and LLMs working with this collection.

## Overview

Federal Emergency Management Administration (FEMA) data clipped to Philadelphia. Please note, FEMA is moving away from solely using '100-year' and '500-year' flood terminology by emphasizing the more accurate and technical phrase '1-percent annual chance flood' for a 100-year flood and '0.2-percent annual chance flood' for a 500-year flood, focusing on the probability of occurrence rather than the time frame implied by the 'year' designation. This collection mirrors the `FEMA_100_Flood_Plain_2007` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/fema_100_flood_plain_2007/fema_100_flood_plain_2007.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`fema_100_flood_plain_2007.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as released by fema ([source](https://opendataphilly.org/datasets/fema-flood-plain/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
