# AGENTS.md — Certified for Rental Suitability

Guidance for AI agents and LLMs working with this collection.

## Overview

Properties that have applied and been approved as suitable for renting.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/li_rental_suitability/li_rental_suitability.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one Certificate of Rental Suitability. The table has no geometry.

- `licensenumber` — the rental license. A license has many certificates. Almost all match `licensenum` in `li_business_licenses`.
- `crs_createddate` — when the certificate was issued.
- `address`, `unit_type`, `unit_num`, `zip` — the rental address.

## Data quality & usage notes

Join to `li_business_licenses` on the license number for the location, the owner and the license status.

## Example queries

Certificates per year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(crs_createddate) AS year, count(*) AS certificates
FROM read_parquet(getvariable('base') || '/property/li_rental_suitability/li_rental_suitability.parquet')
GROUP BY 1 ORDER BY 1 DESC LIMIT 5;
```

## Versions

`li_rental_suitability.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/certified-for-rental-suitability/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
