# AGENTS.md — Historic Political Ward Divisions (September 2012)

Guidance for AI agents and LLMs working with this collection.

## Overview

Philadelphia political ward divisions as drawn in September 2012. Wards and ward divisions change over time. Map an election with the boundaries in effect on its date. OpenDataPhilly collected these editions from PASDA, Azavea, Robert Cheetham's archives, and open records requests to the City, and made their attribute tables match across years.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/historic_ward_divisions_2012_09/historic_ward_divisions_2012_09.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`historic_ward_divisions_2012_09.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/historic-political-wards-divisions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
