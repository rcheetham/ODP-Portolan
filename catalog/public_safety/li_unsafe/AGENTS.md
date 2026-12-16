# AGENTS.md — L&I Unsafe Buildings

Guidance for AI agents and LLMs working with this collection.

## Overview

Buildings that the Department of Licenses and Inspections cited as unsafe. The City publishes them with the code violations dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_unsafe/li_unsafe.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`li_unsafe.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/licenses-and-inspections-code-violations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
