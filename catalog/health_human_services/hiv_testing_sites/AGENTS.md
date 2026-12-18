# AGENTS.md — HIV Testing Sites

Guidance for AI agents and LLMs working with this collection.

## Overview

This point layer contains the locations of HIV testing sites in the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/hiv_testing_sites/hiv_testing_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `SITE_NAME` — the organization, such as `PHILADELPHIA DEPARTMENT OF PUBLIC HEALTH`. Many sites share one organization.
- `SUB_NAME` — the site, such as `HEALTH CENTER 9`.
- `ADDRESS`, `LOCATION_DETAIL`, `ZIP_CODE` — the location. `ZIP_CODE` is stored as a decimal number.
- `PHONE`, `HOURS` — contact details. `HOURS` is null on most rows.
- `PHONE_EXTENSION`, `ADDTL_INFO` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT SITE_NAME, count(*) AS sites
FROM read_parquet(getvariable('base') || '/health_human_services/hiv_testing_sites/hiv_testing_sites.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`hiv_testing_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/hiv-testing-sites/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
