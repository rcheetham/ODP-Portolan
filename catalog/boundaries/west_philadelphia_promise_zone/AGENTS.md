# AGENTS.md — West Philadelphia Promise Zone

Guidance for AI agents and LLMs working with this collection.

## Overview

Area designated by the U.S. Department of Housing and Urban Development deeming West Philadelphia as a Promise Zone.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/west_philadelphia_promise_zone/west_philadelphia_promise_zone.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer holds one polygon and no attribute columns besides the publisher's object ID and shape measures.

## Example queries

Census tracts that touch the Promise Zone:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT t.* EXCLUDE (geometry, bbox)
FROM read_parquet(getvariable('base') || '/boundaries/census_tracts_2010/census_tracts_2010.parquet') t,
     read_parquet(getvariable('base') || '/boundaries/west_philadelphia_promise_zone/west_philadelphia_promise_zone.parquet') z
WHERE ST_Intersects(t.geometry, z.geometry)
LIMIT 10;
```

## Versions

`west_philadelphia_promise_zone.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/west-philadelphia-promise-zone/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
