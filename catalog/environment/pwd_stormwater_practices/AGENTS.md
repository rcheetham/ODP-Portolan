# AGENTS.md — Stormwater Management Practice Polygons

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer represents Green Stormwater Infrastructure Stormwater Management Practice types. Integrating Green Stormwater Infrastructure (GSI) into a highly developed area such as Philadelphia requires a decentralized and creative approach to planning and design.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_stormwater_practices/pwd_stormwater_practices.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

GSI is green stormwater infrastructure. The `smp_*` and practice columns count the stormwater management practices of each project.

- `gsi_system_id` — such as `N/A`, `01386` or `64582`. Null on some rows.
- `gsi_system_type` — such as `Tree Trench`, `Subsurface Basin` or `Rain Garden`.
- `status` — such as `Complete`, `Design` or `Construction`. `Complete` is most rows. Null on some rows.
- `project_number` — such as `2007-CORP-635-01`, `2006-HUNT-445-01` or `2007-CECI-556-01`.
- `year_installed` — from `0` to `2026`. Null on some rows.
- `zip_code` — such as `19104`, `19143` or `19124`. Null on some rows.
- `council_district` — such as `5`, `3` or `4`. Null on some rows.
- `gsi_planning_district` — such as `N/A`, `4` or `1`. `N/A` is most rows. Null on some rows.
- `project_type` — such as `Private - Regulations`, `Public - Complete` or `Public - Upcoming`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

`year_installed` is `0` on some rows. Treat it as unknown.

## Example queries

Rows per `project_type`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "project_type", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_stormwater_practices/pwd_stormwater_practices.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_stormwater_practices/pwd_stormwater_practices.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_stormwater_practices.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-stormwater-management-practice-polygons/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
