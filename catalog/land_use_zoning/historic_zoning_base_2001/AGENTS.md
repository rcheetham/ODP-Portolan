# AGENTS.md — Historic Zoning Base Map (2001)

Guidance for AI agents and LLMs working with this collection.

## Overview

The City of Philadelphia made a major revision of the zoning code and base maps in 2012. These shapefiles provide a few historic versions of zoning data up to the time of the zoning code change.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/historic_zoning_base_2001/historic_zoning_base_2001.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's zoning base maps before the 2012 code revision, kept by OpenDataPhilly as zipped shapefiles. Use `zoning_basedistricts` for current zoning. Each row is one zoning polygon of 2001. `CODE` is the district code. `AREA`, `PERIMETER`, `ZONING_` and `ZONING_ID` are ArcInfo coverage columns.

- `AREA` — from `0.0026` to `15399706`.
- `PERIMETER` — from `0.24829` to `42764.6`.
- `ZONING_` — unique on every row, such as `2`.
- `ZONING_ID` — from `0` to `23195`.
- `CODE` — such as `C2`, `R10` or `R9A`. Null on some rows.
- `CATEGORY` — such as `RES2`, `COM1` or `RES3`. Null on some rows.

## Data quality & usage notes

The geometry is polygon.

## Example queries

Rows per `CATEGORY`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "CATEGORY", count(*) AS n
FROM read_parquet(getvariable('base') || '/land_use_zoning/historic_zoning_base_2001/historic_zoning_base_2001.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "AREA", "PERIMETER", "ZONING_", "ZONING_ID", "CODE"
FROM read_parquet(getvariable('base') || '/land_use_zoning/historic_zoning_base_2001/historic_zoning_base_2001.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`historic_zoning_base_2001.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/historic-philadelphia-zoning/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
