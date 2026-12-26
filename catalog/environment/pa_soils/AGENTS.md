# AGENTS.md — PA Soil Survey (Statewide)

Guidance for AI agents and LLMs working with this collection.

## Overview

A digital soil survey, the most detailed level of soil geographic data developed by the National Cooperative Soil Survey. PASDA publishes this layer for all of Pennsylvania.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pa_soils/pa_soils.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer covers all of Pennsylvania. It is the SSURGO map unit polygon layer.
The NRCS [layer help](https://sdmdataaccess.sc.egov.usda.gov/LayerHelp.htm)
names its attributes:

- `AREASYMBOL` — "survey area symbol". Philadelphia is the survey area `PA101`.
- `SPATIALVER` — "survey area spatial version".
- `MUSYM` — "map unit symbol", such as `Ub`.
- `MUKEY` — "map unit key". It is the key into the SSURGO tables of soil
  properties, which this catalog does not mirror.
- `Shape_Length`, `Shape_Area` — computed by the source in its own coordinate
  system. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

- Each `MUKEY` has one `MUSYM`, and each pair of `AREASYMBOL` and `MUSYM` has
  one `MUKEY`. A `MUSYM` alone is not unique across survey areas.
- The geometry is multipolygon or polygon.

## Example queries

The map unit at City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "AREASYMBOL", "MUSYM", "MUKEY"
FROM read_parquet(getvariable('base') || '/environment/pa_soils/pa_soils.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

The area of each map unit in the Philadelphia survey area, in square miles:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "MUSYM", "MUKEY",
       round(sum(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', always_xy := true))) / 27878400, 2) AS sq_mi
FROM read_parquet(getvariable('base') || '/environment/pa_soils/pa_soils.parquet')
WHERE "AREASYMBOL" = 'PA101'
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

`pa_soils.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-nrcs-soil-survey/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
