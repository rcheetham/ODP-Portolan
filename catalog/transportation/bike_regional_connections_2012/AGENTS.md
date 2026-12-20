# AGENTS.md — Bike Network Supporting Datasets: Regional Connections (2012)

Guidance for AI agents and LLMs working with this collection.

## Overview

The Streets Department combined data from several City departments as supporting data for bike network routing. The source calls it experimental and a work in progress.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/bike_regional_connections_2012/bike_regional_connections_2012.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The Streets Department made these layers in 2012 as supporting data for bike routing. The source calls them experimental. They are a snapshot and do not show the current bike network. `bike_network` holds the current one. Each row is one trail or bicycle route that connects the city to a neighbouring municipality.

- `Id` — such as `0`, `2` or `3`.
- `MUNI` — such as `Abington Township`, `Bensalmen, Tinicum` or `Camden`.
- `TYPE` — one of `Trail` or `Bicycle Route`. `Trail` is most rows.
- `NAME` — such as `Pennypack Trail/Lorimer Trail`, `Ben Franklin Bridge Walkway` or `Bicyclist Baltimore Pike`.
- `STATUS` — such as `Completed`, `Completed, Dirt` or `Not Signed, Designated`.
- `CONTACT` — such as `Andy Hamilton, ECGA` or `DRPA`.
- `Shape` — null on every row.
- `Shape_Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is linestring or multilinestring.

## Example queries

Rows per `MUNI`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "MUNI", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/bike_regional_connections_2012/bike_regional_connections_2012.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/bike_regional_connections_2012/bike_regional_connections_2012.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`bike_regional_connections_2012.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/bike-network-supporting-datasets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
