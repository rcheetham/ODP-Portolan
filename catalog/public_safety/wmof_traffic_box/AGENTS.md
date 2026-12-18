# AGENTS.md — World Meeting of Families Traffic Box

Guidance for AI agents and LLMs working with this collection.

## Overview

Traffic box for the 2015 World Meeting of Families in Philadelphia, PA. The boundaries and bordering streets were released during a press conference at City Hall on August 5th, 2015.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/wmof_traffic_box/wmof_traffic_box.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon. `NAME` is ` WMoF Traffic Box`, with a leading space.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT trim(NAME) AS name, round(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true)) / 27878400, 2) AS sq_mi
FROM read_parquet(getvariable('base') || '/public_safety/wmof_traffic_box/wmof_traffic_box.parquet');
```

## Versions

`wmof_traffic_box.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/world-meeting-of-families-traffic-box/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
