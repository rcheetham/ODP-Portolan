# AGENTS.md — World Meeting of Families Secure Perimeter

Guidance for AI agents and LLMs working with this collection.

## Overview

Secure perimeter for the 2015 World Meeting of Families in Philadelphia, PA.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/wmof_secure_perimeter/wmof_secure_perimeter.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Two lines, with no attributes besides the geometry. They show the secure perimeter for the 2015 World Meeting of Families.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ST_GeometryType(geometry) AS type, round(ST_Length(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true)) / 5280, 2) AS miles
FROM read_parquet(getvariable('base') || '/public_safety/wmof_secure_perimeter/wmof_secure_perimeter.parquet');
```

## Versions

`wmof_secure_perimeter.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/world-meeting-of-families-secure-perimeter/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
