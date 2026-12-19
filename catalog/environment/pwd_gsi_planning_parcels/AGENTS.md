# AGENTS.md — Green Stormwater Infrastructure (GSI) Planning Parcels

Guidance for AI agents and LLMs working with this collection.

## Overview

PWD Parcels with fields added that help categorize parcels by Green Stormwater Infrastructure (GSI) Planning program and standardize ownership or ownership category and summarize impervious cover by surface type.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_gsi_planning_parcels/pwd_gsi_planning_parcels.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pwd_gsi_planning_parcels.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-gsi-planning-parcels/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
