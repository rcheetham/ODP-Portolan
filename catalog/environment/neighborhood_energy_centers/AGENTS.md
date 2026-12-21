# AGENTS.md — Neighborhood Energy Centers

Guidance for AI agents and LLMs working with this collection.

## Overview

DHCD supports the Energy Coordinating Agency’s (ECA) Neighborhood Energy Centers, through which residents can complete applications to seek bill payment assistance, learn how to conserve water, gas and electricity, and obtain energy counseling.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/neighborhood_energy_centers/neighborhood_energy_centers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`neighborhood_energy_centers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/neighborhood-energy-centers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
