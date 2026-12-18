# AGENTS.md — LandCare Program

Guidance for AI agents and LLMs working with this collection.

## Overview

The Philadelphia LandCare layer is an inventory of all vacant parcels that have received the "Clean and Green" stabilization treatment and are currently under maintenance contract with the Pennsylvania Horticultural Society, funded by the City of Philadelphia’s Division of Housing and Community Development. Every spring and fall, additional vacant parcels are stabilized and then added to the maintenance inventory the following year.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/phs_landcare/phs_landcare.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one vacant parcel that received the Clean and Green treatment and is under a Pennsylvania Horticultural Society maintenance contract.

- `address` — the parcel address. It is unique. `addr_range` is the site address range, and many parcels share one range.
- `brt_id` — the OPA account number. Most match `parcel_number` in `opa_properties_public`. Blank on some rows.
- `program` — such as `PLC`, `CLC` or `LandBank`.
- `year`, `season` — when the parcel entered the program. A single space on many rows.
- `stabilized` — `YES` or blank.
- `numparcelssite`, `parcelarea` — the parcels on the site and the parcel area.
- `zipcode`, `district` — the ZIP Code and City Council district. One `zipcode` is not a Philadelphia ZIP Code.

## Example queries

Parcels by program with their OPA land use:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT l.program, o.category_code_description, count(*) AS parcels
FROM read_parquet(getvariable('base') || '/environment/phs_landcare/phs_landcare.parquet') l
JOIN read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o
  ON o.parcel_number = l.brt_id
GROUP BY 1, 2 ORDER BY 3 DESC LIMIT 10;
```

## Versions

`phs_landcare.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/landcare-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
