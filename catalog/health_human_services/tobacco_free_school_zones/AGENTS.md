# AGENTS.md — Tobacco-Free School Zones

Guidance for AI agents and LLMs working with this collection.

## Overview

Tobacco-free school zones included in the tobacco retailing regulations. This part of the regulation prohibits new tobacco retailer permits within 500 feet of any K-12 school property parcel. This collection mirrors the `TobFreeSchoolZones` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/tobacco_free_school_zones/tobacco_free_school_zones.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer is one multipolygon with no attributes. The description says that it covers the area within 500 feet of any K-12 school parcel, where the City permits no new tobacco retailers.

## Data quality & usage notes

`parcels_in_tobacco_free_zones` lists the parcels inside this area.

## Example queries

Is City Hall in a tobacco-free school zone?

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ST_Contains(geometry, ST_Point(-75.1636, 39.9526)) AS in_zone
FROM read_parquet(getvariable('base') || '/health_human_services/tobacco_free_school_zones/tobacco_free_school_zones.parquet');
```

## Versions

`tobacco_free_school_zones.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/tobacco-free-school-zones/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
