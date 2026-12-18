# AGENTS.md — Center City District Police Boundary

Guidance for AI agents and LLMs working with this collection.

## Overview

The Center City District (CCD) is a business improvement district. The mission is to keep Center City clean, safe, and fun. This collection mirrors the `CCD_POLICE` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ccd_police/ccd_police.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer is one polygon.

- `NAME` — `Center City Police District`.

## Data quality & usage notes

`ccd_boundary` in the boundaries topic is a different polygon for Center City District. Do not use the two as the same area.

## Example queries

Police service areas that touch the district:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT p.psa_num
FROM read_parquet(getvariable('base') || '/public_safety/ccd_police/ccd_police.parquet') c
JOIN read_parquet(getvariable('base') || '/boundaries/police_service_areas/police_service_areas.parquet') p
  ON ST_Intersects(c.geometry, p.geometry)
ORDER BY 1;
```

## Versions

`ccd_police.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/center-city-district-police-boundary/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
