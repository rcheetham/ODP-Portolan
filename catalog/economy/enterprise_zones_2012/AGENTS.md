# AGENTS.md — Philadelphia Enterprise Zones

Guidance for AI agents and LLMs working with this collection.

## Overview

Please note that the enterprise zones expired in the early 2000s, therefore this dataset has been archived, and will not be updated, but remains for historical analysis purposes. Data includes commercial and industrial zones, i.e.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/enterprise_zones_2012/enterprise_zones_2012.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `PERIMETER` — one of `21009.7`, `78984.5` or `296474`.
- `ENTZN_` — unique on every row, such as `2`.
- `ENTZN_ID` — unique on every row, such as `1`.
- `AREA` — `0` on every row.
- `Shape` — null on every row.
- `Shape_Length`, `Shape_Area` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID_1`, `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The PASDA metadata lists the columns `AREA`, `PERIMETER`, `ENTERZONES` and `ENTERZON_1` with no definitions.
The geometry is polygon.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/enterprise_zones_2012/enterprise_zones_2012.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`enterprise_zones_2012.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/enterprise-zones/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
