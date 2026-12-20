# AGENTS.md — Bike Network Supporting Datasets: Bike Network (2012)

Guidance for AI agents and LLMs working with this collection.

## Overview

The Streets Department combined data from several City departments as supporting data for bike network routing. The source calls it experimental and a work in progress.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/bike_network_2012/bike_network_2012.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The Streets Department made these layers in 2012 as supporting data for bike routing. The source calls them experimental. They are a snapshot and do not show the current bike network. `bike_network` holds the current one. Each row is one street segment of the 2012 bike network. Nearly every `SEG_ID` above `0` joins to `seg_id` in `street_centerline`. `ONEWAY` is `B` for both directions, and `FT` or `TF` for one direction along or against the drawn line.

- `SEG_ID` — from `100002` to `1080581`.
- `STREETNAME` — such as `SPRUCE ST`, `TORRESDALE AVE` or `HAVERFORD AVE`.
- `ST_CODE` — from `9205` to `89710`.
- `ONEWAY` — one of `B`, `FT` or `TF`. `B` is most rows.
- `CLASS` — such as `3`, `2` or `4`.
- `TYPE` — such as `C`, `B` or `S`. `C` is most rows.
- `SHAPE` — null on every row.
- `SHAPE_Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is linestring.

## Example queries

Rows per `TYPE`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "TYPE", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/bike_network_2012/bike_network_2012.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/bike_network_2012/bike_network_2012.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`bike_network_2012.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/bike-network-supporting-datasets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
