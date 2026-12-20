# AGENTS.md — Water Department Grants Disbursed

Guidance for AI agents and LLMs working with this collection.

## Overview

Collection Process: This data set reflects the recipients, award amounts, and project sites for grant money disbursed by the Philadelphia Water Department. It includes the Stormwater Management Incentive Program, the Soak It Up!

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_soak_it_up_sites/pwd_soak_it_up_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

GSI is green stormwater infrastructure. The `smp_*` and practice columns count the stormwater management practices of each project.

- `gsi_system_id` — unique on every row, such as `1051-18-1`.
- `gsi_system_type` — such as `Tree Trench`, `Rain Garden` or `Bumpout`.
- `project_number` — such as `50051`, `50175` or `50041`.
- `project_name` — such as `American Street Corridor Improvements`.
- `partner_organization` — such as `Southwest CDC`, `Make the World Better` or `Friends of Eastern State Penitentiary`.
- `zip_code` — such as `19142`, `19122` or `19143`.
- `council_district` — such as `2`, `5` or `3`.
- `gsi_planning_district` — such as `1`, `3` or `2`.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

Rows per `partner_organization`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "partner_organization", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_soak_it_up_sites/pwd_soak_it_up_sites.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_soak_it_up_sites/pwd_soak_it_up_sites.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_soak_it_up_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-water-department-grants-disbursed/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
