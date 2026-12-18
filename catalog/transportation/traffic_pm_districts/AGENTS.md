# AGENTS.md — Traffic Preventative Maintenance Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer was developed to aid the Traffic Division in planning, organizing, and maintaining traffic flow within the City of Philadelphia. Examples include: the maintenance and placing of stop signs and signals and monitoring street travel direction. This collection mirrors the `Traf_PM_Dist` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/traffic_pm_districts/traffic_pm_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one traffic preventive maintenance district.

- `pm_dist` — the district code, such as `1127`. It is unique. Its first digit is always `district`.
- `district` — the traffic district, 1 to 3.
- `sub_dist` — the subdistrict, such as `1A` or `3D`.
- `pm_poly` — a two-character polygon number. It repeats across districts.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT district, sub_dist, count(*) AS pm_districts
FROM read_parquet(getvariable('base') || '/transportation/traffic_pm_districts/traffic_pm_districts.parquet')
GROUP BY 1, 2 ORDER BY 1, 2;
```

## Versions

`traffic_pm_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/traffic-preventative-maintenance-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
