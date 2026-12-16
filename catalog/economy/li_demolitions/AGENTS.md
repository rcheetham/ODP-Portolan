# AGENTS.md — Building Demolitions

Guidance for AI agents and LLMs working with this collection.

## Overview

"Inventory of building demolitions occurring within the City of Philadelphia. This includes both demolitions performed by private owners/contractors and by the Department of Licenses and Inspections due to dangerous building conditions."

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_demolitions/li_demolitions.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `caseorpermitnumber` — the permit or violation case. A few values repeat.
- `record_type` — `PERMIT` or `VIOLATION CASE`.
- `typeofwork` — `FULL`, `MINOR DEMOLITION`, `CITY DEMOLITION`, `TANKRI`, `CASE`, and others.
- `city_demo` — `YES` when the City performed the demolition.
- `status` — mostly `COMPLETED`.
- `start_date`, `completed_date`, `mostrecentinsp` — dates. Some `completed_date` values are in the future.
- `applicanttype`, `applicantname`, `contractorname`, `contractor*` — who applied and who did the work.
- `systemofrecord` — `HANSEN` or `ECLIPSE`, the L&I system that holds the record. `posse_jobid` is set only on `ECLIPSE` rows.
- `censustract` — two formats: a six-digit code such as `016902` and a decimal such as `169.02`.
- `council_district` — null on every `HANSEN` row.
- `opa_account_num` — the OPA account. Almost every value matches `parcel_number` in `opa_properties_public`.
- `geocode_x`, `geocode_y` — the City's geocode in the State Plane projection (EPSG:2272, feet). The geometry holds the same point in longitude and latitude.
- `typeofworkdescription`, `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

A few rows have no geometry.

Normalise `censustract` before you join to the census tracts.

## Example queries

Demolitions per year, City and private:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(start_date) AS year, city_demo, count(*) AS demolitions
FROM read_parquet(getvariable('base') || '/economy/li_demolitions/li_demolitions.parquet')
GROUP BY ALL ORDER BY 1, 2;
```

Demolitions per council district, from the geometry:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.district, count(*) AS demolitions
FROM read_parquet(getvariable('base') || '/economy/li_demolitions/li_demolitions.parquet') x
JOIN read_parquet(getvariable('base') || '/boundaries/council_districts_2024/council_districts_2024.parquet') d
  ON ST_Intersects(x.geometry, d.geometry)
GROUP BY 1 ORDER BY 1;
```

## Versions

`li_demolitions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/building-demolitions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
