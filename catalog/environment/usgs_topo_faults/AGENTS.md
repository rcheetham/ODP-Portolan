# AGENTS.md — Topographic Change in Philadelphia: Fault Lines

Guidance for AI agents and LLMs working with this collection.

## Overview

The U.S. Geological Survey mapped how the land surface of the Frankford and Germantown 7.5-minute quadrangles changed during the last century, for the U.S. Army Corps of Engineers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/usgs_topo_faults/usgs_topo_faults.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The U.S. Geological Survey made the layers of this service in 2000 for the Frankford and Germantown 7.5-minute quadrangles. They cover part of north and northwest Philadelphia, not the whole city. Each row is one mapped fault line.

- `FNODE_` — such as `946`, `713` or `43`.
- `TNODE_` — from `707` to `1127`.
- `LPOLY_` — such as `18`, `12` or `41`.
- `RPOLY_` — such as `13`, `10` or `18`.
- `LENGTH` — from `543.757` to `7327.81`.
- `FAULTS_` — from `1` to `15`.
- `FAULTS_ID` — from `167` to `293`.
- `Shape` — null on every row.
- `Shape_Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is linestring.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/usgs_topo_faults/usgs_topo_faults.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`usgs_topo_faults.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/topographic-change-in-philadelphia/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
