# AGENTS.md — Licenses and Inspections Permit Documents

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains information about eCLIPSE permit documents of the three following types: certificates of occupancy, variances, and denials. The document link field takes users to the documents themselves.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permit_documents/li_permit_documents.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one document issued for a permit.

- `permitnumber`, `jobid` — the permit. A permit can have more than one document. Most permit numbers match `permitnumber` in `li_permits`.
- `documenttype` — `Certificate of Occupancy`, `Lawful Occupancy Document`, `Denial` or `Variance`.
- `documentdate` — when the document was issued.
- `documentlink` — a link to the document on `eclipse.phila.gov`. It is unique.
- `permitstatus` — the permit status, mostly `Completed`.
- `addressobjectid`, `address`, `unit_type`, `unit_num`, `zip` — the address.
- `opa_account_num`, `opa_owner` — the OPA property and owner. Most `opa_account_num` values match `parcel_number` in `opa_properties_public`.
- `geocode_x`, `geocode_y` — the location in the City's projected coordinates. Use `geometry` instead.
- `specificlocation` — null on every row.

## Data quality & usage notes

- A small number of rows have no geometry.
- Some addresses are test records that start with `FOR TESTING ONLY`. Exclude them.

## Example queries

Certificates of occupancy with their property:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.permitnumber, d.documentdate, o.location, o.category_code_description
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_permit_documents/li_permit_documents.parquet') d
JOIN read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o
  ON o.parcel_number = d.opa_account_num
WHERE d.documenttype = 'Certificate of Occupancy'
ORDER BY d.documentdate DESC LIMIT 5;
```

## Versions

`li_permit_documents.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-permit-documents/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
