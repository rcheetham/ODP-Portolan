# AGENTS.md — PA Interstate Mile Markers

Guidance for AI agents and LLMs working with this collection.

## Overview

Point locations of Pennsylvania Interstate mile markers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_interstate_mile_markers/pa_interstate_mile_markers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ST_RT_NO` — such as `0080`, `0081` or `0079`.
- `GPID` — unique on every row, such as `19515`.
- `SEG_NO` — such as `0010`, `0002` or `0020`.
- `MILE_MARKE` — from `0` to `347`.
- `MSLINK` — unique on every row, such as `19515`.
- `CTY_CODE` — such as `02`, `25` or `62`.
- `JURIS`, `GIS_UPDATE`, `GIS_GEOMET` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
`CTY_CODE` is PennDOT's county code. `67` is Philadelphia. In `pa_bridges`, every row with `CTY_CODE = '67'` lies inside the city.
The geometry is point.

## Example queries

Rows per `ST_RT_NO`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "ST_RT_NO", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_interstate_mile_markers/pa_interstate_mile_markers.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_interstate_mile_markers/pa_interstate_mile_markers.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_interstate_mile_markers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-interstate-mile-markers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
