# AGENTS.md — PrEP Providers

Guidance for AI agents and LLMs working with this collection.

## Overview

This point layer contains the locations of PrEP providers in the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/prep_providers/prep_providers.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `SITE_NAME` — the organization. Many sites share one organization.
- `SUB_NAME` — the site.
- `ADDRESS`, `LOCATION_DETAIL`, `ZIP_CODE` — the location. `ZIP_CODE` is stored as a decimal number.
- `PHONE`, `PHONE_EXTENSION` — contact details.
- `ADDTL_INFO` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT SITE_NAME, count(*) AS sites
FROM read_parquet(getvariable('base') || '/health_human_services/prep_providers/prep_providers.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`prep_providers.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/prep-providers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
