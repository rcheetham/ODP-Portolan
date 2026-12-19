# AGENTS.md — Licenses and Inspections Clean and Seal

Guidance for AI agents and LLMs working with this collection.

## Overview

Address, date of abatement, and more for properties that have been cleaned and sealed by the L&I Clean & Seal Unit.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_clean_seal/li_clean_seal.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `workordernumber` — the work order. It is unique on every row. Older numbers are plain digits and newer ones read `WO-2026-011718`.
- `workordertype` — `CLIP C&S`, `CLEAN&SEAL` or `CLEAN AND SEAL`. The three name the same work in different systems.
- `workorderstatus` — such as `Approved`, `CLOSED` or `CANCELLED`. `workordercompleteddate` — when the work was done.
- `casenumber`, `casecreateddate`, `casecompleteddate`, `mostrecentinvestigation` — the L&I case behind the work order. Older case numbers are plain digits and newer ones read `CF-2025-041801`.
- `casepriority`, `council_district`, `posse_jobid` — null on the HANSEN rows, which are most rows.
- `caseresponsibility` — the unit, such as `CLIP` or `HCEU`.
- `opa_account_num`, `opa_owner` — the OPA account and owner. The Philadelphia Housing Authority and the Philadelphia Land Bank are the most common owners.
- `address`, `unit_type`, `unit_num`, `zip`, `addressobjectid`, `parcel_id_num`, `censustract` — the place. `zip` is ZIP+4, often with `-0000`. `censustract` mixes formats, such as `138` and `169.02`.
- `geocode_x`, `geocode_y` — projected coordinates, not longitude and latitude. Use `geometry` for maps and joins.
- `systemofrecord` — `HANSEN` or `ECLIPSE`. The City metadata catalog says ECLIPSE holds records from March 2020 and HANSEN the records before.
- `gdb_geomattr_data` — null on every row.

## Data quality & usage notes

The table holds every work order from 2000 on, in one file.

Most rows with an `opa_account_num` match a `parcel_number` in `opa_properties_public`. One row has an address that starts with `FOR TESTING ONLY`. A few rows have no geometry.

## Example queries

Work orders per year of completion:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(workordercompleteddate) AS year, count(*) AS work_orders
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_clean_seal/li_clean_seal.parquet')
GROUP BY 1 ORDER BY 1;
```

The properties with the most work orders:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT opa_account_num, any_value(address) AS address, count(*) AS work_orders
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_clean_seal/li_clean_seal.parquet')
WHERE opa_account_num IS NOT NULL
GROUP BY 1 ORDER BY 3 DESC
LIMIT 20;
```

## Versions

`li_clean_seal.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-clean-and-seal/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
