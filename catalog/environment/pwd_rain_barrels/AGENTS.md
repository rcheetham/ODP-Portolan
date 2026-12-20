# AGENTS.md — Rain Barrels

Guidance for AI agents and LLMs working with this collection.

## Overview

Rain Barrels installed under PWD's Rain Barrel Workshop and Installation program, which ran from 2006 to 2014.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_rain_barrels/pwd_rain_barrels.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `id` — from `2` to `32974700`. Null on some rows.
- `address` — such as `Philadelphia, PA`, `1719 N 05th ST` or `1127 E Barringer St`.
- `zip` — such as `19119`, `19128` or `19143`. Null on some rows.
- `lat` — from `39.894` to `40.3966`. Null on some rows.
- `long_` — from `-75.751` to `-74.7955`. Null on some rows.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

Some rows have coordinates outside the city, and a few have only `Philadelphia, PA` as the address. Clip to the city before you count by area.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_rain_barrels/pwd_rain_barrels.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_rain_barrels.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-rain-barrels/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
