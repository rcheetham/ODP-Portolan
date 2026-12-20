# AGENTS.md — Rain Gauges

Guidance for AI agents and LLMs working with this collection.

## Overview

The purpose of this data is to describe the Rain Gauges both locationally and via their attributes. This data shows the location and attributes of Rain Gauges throughout the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_rain_gauges/pwd_rain_gauges.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one rain gauge of the Water Department.

- `x_coord` — from `-75.3218` to `-74.972`.
- `y_coord` — from `39.8896` to `40.1666`.
- `facilityname` — unique on every row, such as `RG_01`.
- `facilityid` — unique on every row, such as `0233c938-b8a6-4508-b68f-581d8426395b`.
- `system`, `owner` — each holds one value on every row, so they carry no information.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_rain_gauges/pwd_rain_gauges.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_rain_gauges.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-rain-gauges/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
