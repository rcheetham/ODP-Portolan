# AGENTS.md — PA Tornadoes, 1950-2004

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes location touchdown points and corresponding dates of Tornadoes in Pennsylvania from 1950 to 2004, according to the National Weather Service's Storm Prediction Center (SPC). Data originates from the Severe Thunderstorm Database and the National Oceanic and Atmosphere Administration Storm Data publication.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pa_tornadoes_1950_2004/pa_tornadoes_1950_2004.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `TORNADX020` — from `163` to `46481`.
- `YEAR_` — such as `1998`, `1992` or `1985`.
- `NUM` — from `1` to `59`.
- `STATE` — such as `42`, `24` or `36`. `42` is most rows.
- `MONTH_` — such as `7`, `6` or `5`.
- `DAY_` — from `1` to `31`.
- `DATE_` — such as `5/31/1998`, `6/2/1998` or `5/31/1985`.
- `TOR_NO` — from `1` to `1373`.
- `NO_STS` — one of `1`, `2` or `3`. `1` is most rows.
- `STATE_TOR` — one of `1` or `0`. `1` is most rows.
- `STLAT` — from `39.73` to `42.12`.
- `STLON` — from `74.78` to `80.52`.
- `SPLAT` — from `0` to `42.05`.
- `SPLON` — from `0` to `80.48`.
- `LGTH` — from `1` to `690`.
- `WIDTH` — from `2` to `999`.
- `FATAL` — such as `0`, `1` or `2`. `0` is most rows.
- `INJ` — from `0` to `140`.
- `DAMAGE` — from `0` to `45.7`.
- `F_SCALE` — such as `1`, `0` or `2`.
- `SEGNO` — `1` on every row.
- `SHAPE` — null on every row.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

`STLON` and `SPLON` are positive. They are west longitudes written without the minus sign. The geometry has the correct sign.
`SPLAT` and `SPLON` are `0` on half the rows. Treat `0` as no end point recorded.
`STATE` is the state FIPS code. `42` is Pennsylvania. A few rows carry `24`, `34`, `36` or `39`, which are tornadoes from neighbouring states.
The geometry is point.

## Example queries

Rows per `STATE`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "STATE", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pa_tornadoes_1950_2004/pa_tornadoes_1950_2004.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pa_tornadoes_1950_2004/pa_tornadoes_1950_2004.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_tornadoes_1950_2004.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-noaa-tornadoes-1950-2004/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
