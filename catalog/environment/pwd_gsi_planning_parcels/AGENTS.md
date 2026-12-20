# AGENTS.md — Green Stormwater Infrastructure (GSI) Planning Parcels

Guidance for AI agents and LLMs working with this collection.

## Overview

PWD Parcels with fields added that help categorize parcels by Green Stormwater Infrastructure (GSI) Planning program and standardize ownership or ownership category and summarize impervious cover by surface type.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_gsi_planning_parcels/pwd_gsi_planning_parcels.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

GSI is green stormwater infrastructure. The `smp_*` and practice columns count the stormwater management practices of each project.

- `parcelid` — unique on every row, such as `1`.
- `tencode` — such as `2305500740`, `2800001121` or `6302000100`. Null on some rows.
- `address` — such as `740 S CHRISTOPHER COLUMBUS BLVD` or `1121 N DELAWARE AVE`.
- `owner1` — such as `PHILADELPHIA HOUSING AUTH`, `CITY OF PHILA` or `PHILADELPHIA LAND BANK`.
- `owner2` — such as `OF PHILADELPHIA` or `DEPT OF PUBLIC PROP`.
- `bldg_desc` — such as `ROW 2 STY MASONRY`, `ROW B/GAR 2STY MASONRY` or `VAC LAND RES < ACRE`.
- `imperv_area` — from `0` to `19622444`. Null on some rows.
- `bc_landuse` — such as `Building` or `Lot`. `Building` is most rows.
- `bc_type` — such as `Other`, `Vacant` or `Store`. `Other` is most rows.
- `imp_roof` — from `0` to `2502228`.
- `imp_ground` — from `0` to `25464161`.
- `imp_total` — from `0` to `26544600`.
- `natural_ground` — from `-317.58` to `30627145`.
- `total_ground` — from `-195.04` to `37811571`.
- `council_district` — such as `Council District 7`, `Council District 2` or `Council District 1`.
- `pcpc_district` — such as `South`, `North` or `Upper North`.
- `public_private` — one of `PRIVATE`, `PUBLIC_NONCITY` or `CITY`. `PRIVATE` is most rows.
- `program` — such as `RESIDENTIAL`, `COMMERCIAL_INDUSTRIAL` or `VACANT`. `RESIDENTIAL` is most rows.
- `owner_category` — such as `RESIDENTIAL_UNDER_4_UNITS`, `PRIVATE_NONRES` or `COMMERCIAL_PROPERTY`. `RESIDENTIAL_UNDER_4_UNITS` is most rows.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

`natural_ground` and `total_ground` are negative on a few rows.

## Example queries

Rows per `program`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "program", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_planning_parcels/pwd_gsi_planning_parcels.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "parcelid", "tencode", "address", "owner1", "owner2", "bldg_desc", "imperv_area", "bc_landuse", "bc_type", "imp_roof", "imp_ground", "imp_total", "natural_ground", "total_ground", "council_district"
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_planning_parcels/pwd_gsi_planning_parcels.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`pwd_gsi_planning_parcels.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-gsi-planning-parcels/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
