# AGENTS.md — L&I Imminently Dangerous Buildings

Guidance for AI agents and LLMs working with this collection.

## Overview

Buildings that the Department of Licenses and Inspections cited as imminently dangerous. The City publishes them with the code violations dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_imm_dang/li_imm_dang.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `casenumber`, `violationnumber` — the case and the violation, unique per row.
- `violationcode`, `violationcodetitle` — `PM15-110.1` and `ID STRUCTURE` on every row.
- `casecreateddate`, `violationdate`, `mostrecentinvestigation`, `novinitialreinvestigationdate`, `finalnovissuedate` — dates.
- `address`, `zip`, `censustract`, `council_district`, `addressobjectid`, `parcel_id_num` — the property.
- `opa_account_num` — the OPA account. Almost every value matches `parcel_number` in `opa_properties_public`.
- `opa_owner` — the owner from OPA.
- `geocode_x`, `geocode_y` — the City's geocode in the State Plane projection (EPSG:2272, feet). The geometry holds the same point in longitude and latitude.
- `casecompleteddate`, `violationresolutiondate`, `violationresolutioncode`, `unit_type`, `unit_num`, `systemofrecord`, `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

`violationresolutiondate` is null on every row, as in `li_unsafe`. If L&I removes a violation when it is resolved, only the versions of this collection keep it.

## Example queries

Imminently dangerous buildings by the year the case opened:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(casecreateddate) AS year, count(*) AS buildings
FROM read_parquet(getvariable('base') || '/public_safety/li_imm_dang/li_imm_dang.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`li_imm_dang.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is daily ([source](https://opendataphilly.org/datasets/licenses-and-inspections-code-violations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
