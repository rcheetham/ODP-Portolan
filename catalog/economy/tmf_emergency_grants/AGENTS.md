# AGENTS.md — TMF Emergency Grant Program

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset reflects the businesses that received emergency grant funding through The Merchants Fund Emergency Grant Program. The program is administered by The Merchants Fund and funded by the Philadelphia Department of Commerce to support businesses experiencing unexpected emergencies.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/tmf_emergency_grants/tmf_emergency_grants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`tmf_emergency_grants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/tmf-emergency-grants/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
