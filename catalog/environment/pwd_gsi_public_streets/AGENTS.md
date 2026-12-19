# AGENTS.md — Green Stormwater Infrastructure Public Projects (streets)

Guidance for AI agents and LLMs working with this collection.

## Overview

Point and line geometric features representing planned and completed Green Stormwater Infrastructure (GSI). This collection mirrors the `GSI_Public_Projects_Street` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_gsi_public_streets/pwd_gsi_public_streets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pwd_gsi_public_streets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-public-projects/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
