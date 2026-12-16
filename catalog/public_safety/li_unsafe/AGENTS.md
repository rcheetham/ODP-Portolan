# AGENTS.md — L&I Unsafe Buildings

Guidance for AI agents and LLMs working with this collection.

## Overview

Buildings that the Department of Licenses and Inspections cited as unsafe. The City publishes them with the code violations dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_unsafe/li_unsafe.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `casenumber`, `violationnumber` — the case and the violation. A case can hold more than one violation.
- `violationcode`, `violationcodetitle` — `UNSAFE STRUCTURE` on most rows, also `VACANT & OPEN` and `DANGEROUS STRUCTURE/PREMISES`.
- `casecreateddate`, `violationdate`, `mostrecentinvestigation`, `novinitialreinvestigationdate`, `finalnovissuedate` — dates.
- `caseresponsibility` — the investigator unit. `CSU INVESTIGATOR` on most rows.
- `address`, `zip`, `censustract`, `council_district`, `addressobjectid`, `parcel_id_num` — the property.
- `opa_account_num` — the OPA account. Almost every value matches `parcel_number` in `opa_properties_public`.
- `opa_owner` — the owner from OPA.
- `geocode_x`, `geocode_y` — the City's geocode in the State Plane projection (EPSG:2272, feet). The geometry holds the same point in longitude and latitude.
- `violationresolutiondate`, `violationresolutioncode`, `unit_type`, `systemofrecord`, `gdb_geomattr_data` — null on every row. `casecompleteddate` is set on one row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

`violationresolutiondate` is null on every row, so the table holds unresolved violations only. If L&I removes a violation when it is resolved, only the versions of this collection keep it.

## Example queries

Unsafe buildings per council district:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT council_district, count(*) AS buildings
FROM read_parquet(getvariable('base') || '/public_safety/li_unsafe/li_unsafe.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

Unsafe buildings with the OPA owner and market value:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT u.address, u.violationcodetitle, o.owner_1, o.market_value
FROM read_parquet(getvariable('base') || '/public_safety/li_unsafe/li_unsafe.parquet') u
JOIN read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o ON o.parcel_number = u.opa_account_num
LIMIT 10;
```

## Versions

`li_unsafe.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/licenses-and-inspections-code-violations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
