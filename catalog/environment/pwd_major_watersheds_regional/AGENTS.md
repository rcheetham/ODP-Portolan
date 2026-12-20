# AGENTS.md — Major Watersheds - Regional

Guidance for AI agents and LLMs working with this collection.

## Overview

Polygon feature class representing major watersheds in Philadelphia. Data was developed originally from either USGS and the 2004 Sanborn DEM (digital elevation model) using ArcHydro watershed extraction tools.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_major_watersheds_regional/pwd_major_watersheds_regional.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one watershed. The regional layer extends the watersheds outside the city limits.

- `watershed` — such as `DD`, `Cobbs` or `Darby`.
- `watershed_name` — such as `Delaware Direct Watershed`, `Cobbs Creek Watershed` or `Darby Creek Watershed`.
- `sq_miles` — such as `0.719486`, `2.99529` or `4.25574`.
- `acres` — such as `460.471`, `1916.99` or `2723.68`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

## Example queries

Rows per `watershed`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "watershed", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_major_watersheds_regional/pwd_major_watersheds_regional.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "watershed", "watershed_name", "sq_miles"
FROM read_parquet(getvariable('base') || '/environment/pwd_major_watersheds_regional/pwd_major_watersheds_regional.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`pwd_major_watersheds_regional.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-major-watersheds-regional/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
