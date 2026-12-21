# AGENTS.md — Pennypack Park Trail Map

Guidance for AI agents and LLMs working with this collection.

## Overview

This is a map of trails in Pennypack Park, Lorimer Park and Pennypack Trust located in Northeast Philadelphia and Montgomery County, PA. Trails were identified and collected using common GPS watches (Garmin, Polar, etc) GPX data and verifying trails visually using high res aerial imagery to accurately adjust to trails.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pennypack_park_trails/pennypack_park_trails.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one trail segment in Pennypack Park, Lorimer Park or the Pennypack Trust lands. Volunteers mapped the trails. `CreationDate` and `EditDate` are epoch milliseconds.

- `MATERIAL` — such as `Dirt`, `Asphalt` or `Gravel`. `Dirt` is most rows. Null on some rows.
- `WIDTH` — such as `5`, `10` or `8`. `5` is most rows. Null on some rows.
- `TRL_LENGTH` — from `0.00153427` to `2.68003`. Null on some rows.
- `NAME` — such as `Pennypack Park Trail`, `Pennypack Trail` or `Pennypack Bike Trail`. `Pennypack Park Trail` is most rows. Null on most rows.
- `PARK_NAME` — such as `Pennypack Creek Park`, `Lorimer Park` or `Pennypack on the Delaware`. `Pennypack Creek Park` is most rows. Null on some rows.
- `RuleID` — such as `3`, `1` or `4`. `3` is most rows. Null on some rows.
- `GlobalID` — unique on every row, such as `{009907F6-4736-4E5E-9C5A-56A3EA2552B3}`.
- `CreationDate` — from `1480617113000` to `1579622370000`.
- `Creator` — such as `navyjay1972` or `sladinj`. `navyjay1972` is most rows.
- `EditDate` — from `1480617113000` to `1579622370000`.
- `Editor` — such as `navyjay1972` or `sladinj`. `navyjay1972` is most rows.
- `SHAPE_LENG`, `Shape_Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is linestring.

## Example queries

Rows per `Creator`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "Creator", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pennypack_park_trails/pennypack_park_trails.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pennypack_park_trails/pennypack_park_trails.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pennypack_park_trails.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pennypack-park-trail-map/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
