# AGENTS.md — Historic Zoning Base Map (2012)

Guidance for AI agents and LLMs working with this collection.

## Overview

The City of Philadelphia made a major revision of the zoning code and base maps in 2012. These shapefiles provide a few historic versions of zoning data up to the time of the zoning code change.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/historic_zoning_base_2012/historic_zoning_base_2012.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's zoning base maps before the 2012 code revision, kept by OpenDataPhilly as zipped shapefiles. Use `zoning_basedistricts` for current zoning. Each row is one zoning polygon of August 2012, under the new code. `LONG_CODE` is the district code as the code writes it.

- `CODE` — such as `RSA5`, `CMX2` or `RM1`.
- `CITYCOR` — such as `0`, `1` or `2`. `0` is most rows.
- `LONG_CODE` — such as `RSA-5`, `CMX-2` or `RM-1`. Null on some rows.
- `ZONINGGROU` — such as `Residential/Residential Mixed-Use`, `Commercial/Commercial Mixed-Use` or `Industrial/Industrial Mixed-Use`. `Residential/Residential Mixed-Use` is most rows.
- `SHAPE_AREA`, `SHAPE_LEN` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

## Example queries

Rows per `ZONINGGROU`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "ZONINGGROU", count(*) AS n
FROM read_parquet(getvariable('base') || '/land_use_zoning/historic_zoning_base_2012/historic_zoning_base_2012.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "CODE", "CITYCOR", "LONG_CODE"
FROM read_parquet(getvariable('base') || '/land_use_zoning/historic_zoning_base_2012/historic_zoning_base_2012.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`historic_zoning_base_2012.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/historic-philadelphia-zoning/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
