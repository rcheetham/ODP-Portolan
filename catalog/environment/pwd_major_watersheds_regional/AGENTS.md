# AGENTS.md — Major Watersheds - Regional

Guidance for AI agents and LLMs working with this collection.

## Overview

Polygon feature class representing major watersheds in Philadelphia. Data was developed originally from either USGS and the 2004 Sanborn DEM (digital elevation model) using ArcHydro watershed extraction tools.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_major_watersheds_regional/pwd_major_watersheds_regional.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pwd_major_watersheds_regional.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-major-watersheds-regional/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
