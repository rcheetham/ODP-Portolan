# AGENTS.md — Green Stormwater Infrastructure Private Projects (retrofits)

Guidance for AI agents and LLMs working with this collection.

## Overview

Private Green Stormwater Infrastructure Project data in a tabular relational database. Location point data is digitized manually with a tracking number. This collection mirrors the `GSI_Private_Projects_Retrofit` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_gsi_private_retrofit/pwd_gsi_private_retrofit.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

GSI is green stormwater infrastructure. The `smp_*` and practice columns count the stormwater management practices of each project.

- `tracking` — unique on every row, such as `2009-WEAV-1224-01`.
- `name` — such as `6225 State Road`, `Talmudical Yeshiva of Philadelphia` or `LINDY ACADEMIA`.
- `trackingnumber` — unique on every row, such as `2009-WEAV-1224-01`.
- `projectname` — such as `6225 State Road`, `Talmudical Yeshiva of Philadelphia` or `1001 E Ontario Street`.
- `overallstatuscategory` — such as `Verified`, `Construction` or `Approved`. `Verified` is most rows.
- `approvaldate` — from 2010 to 2026.
- `smip` — one of `-1` or `0`. `-1` is most rows.
- `garp` — one of `0` or `-1`. `0` is most rows.
- `grantamount` — from `15659` to `13092120`. Null on some rows.
- `surface_infiltration_basin` — one of `0`, `1` or `2`. `0` is most rows.
- `subsurface_infiltration_basin` — such as `0`, `1` or `2`. `0` is most rows.
- `surface_detention_basin` — such as `0`, `1` or `2`. `0` is most rows.
- `subsurface_detention_basin` — such as `0`, `1` or `2`. `0` is most rows.
- `bioinfiltration` — such as `0`, `1` or `2`. `0` is most rows.
- `bioretention` — such as `0`, `1` or `4`. `0` is most rows.
- `cistern` — one of `0` or `1`. `0` is most rows.
- `green_roof` — one of `0` or `1`. `0` is most rows.
- `wq_treatment_device` — one of `0`, `1` or `2`. `0` is most rows.
- `program`, `porous_pavement` — each holds one value on every row, so they carry no information.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

Rows per `overallstatuscategory`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "overallstatuscategory", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_private_retrofit/pwd_gsi_private_retrofit.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_private_retrofit/pwd_gsi_private_retrofit.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_gsi_private_retrofit.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-private-projects/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
