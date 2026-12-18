# AGENTS.md — Affordable Housing Production

Guidance for AI agents and LLMs working with this collection.

## Overview

The Division of Housing and Community Development (DHCD) provides funding to developers to build and maintain affordable housing units throughout the city. This dataset includes all DHCD-funded housing projects completed since 1994 for which there is data.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/affordable_housing_production/affordable_housing_production.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`affordable_housing_production.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/affordable-housing-production/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
