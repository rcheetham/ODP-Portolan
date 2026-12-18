# AGENTS.md — City Facilities (Master Facilities Database)

Guidance for AI agents and LLMs working with this collection.

## Overview

An inventory of buildings and other fixed assets owned, leased, or operated by the City of Philadelphia including buildings, structures, and properties (not including surplus properties). Also known as the Master Facilities Database.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/city_facilities/city_facilities.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`city_facilities.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/city-facilities-master-facilities-database/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
