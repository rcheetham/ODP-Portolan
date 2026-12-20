# AGENTS.md — Topographic Change in Philadelphia: Geology

Guidance for AI agents and LLMs working with this collection.

## Overview

The U.S. Geological Survey mapped how the land surface of the Frankford and Germantown 7.5-minute quadrangles changed during the last century, for the U.S. Army Corps of Engineers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/usgs_topo_geology/usgs_topo_geology.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The U.S. Geological Survey made the layers of this service in 2000 for the Frankford and Germantown 7.5-minute quadrangles. They cover part of north and northwest Philadelphia, not the whole city. Each row is one area of one geologic unit. `MAP_UNIT` is the unit code, and `NAME`, `AGE` and `LITHOLGY` describe it. `AGE` is cut at about thirty characters.

- `AREA` — from `5050.06` to `168420096`.
- `PERIMETER` — from `449.301` to `209002`.
- `GEOLOGY_` — from `2` to `79`.
- `GEOLOGY_ID` — from `1` to `78`.
- `MAP_UNIT` — such as `Tpb`, `Czw` or `Cc`.
- `NAME` — such as `Wissahickon Formation` or `Amphibolite`.
- `AGE` — such as `Tertiary, Miocene`, `Cambrian and Late Proterozoi` or `Cambrian`.
- `THICKNES` — such as `50` or `2000`.
- `LITHOLGY` — such as `Sand and gravel, local clay` or `Quartzite`.
- `Shape` — null on every row.
- `Shape_Length`, `Shape_Area` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

## Example queries

Rows per `THICKNES`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "THICKNES", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/usgs_topo_geology/usgs_topo_geology.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/usgs_topo_geology/usgs_topo_geology.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`usgs_topo_geology.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/topographic-change-in-philadelphia/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
