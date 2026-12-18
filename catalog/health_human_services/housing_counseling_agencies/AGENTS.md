# AGENTS.md — Housing Counseling Agencies

Guidance for AI agents and LLMs working with this collection.

## Overview

DHCD has long supported neighborhood-based and citywide organizations offering housing counseling services to low- and moderate-income people. DHCD-funded services provided by these agencies include mortgage counseling, default and delinquency counseling, tenant support and housing consumer education.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/housing_counseling_agencies/housing_counseling_agencies.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `agency`, `street_address`, `zip_code`, `phone_number`, `website_url` — the agency.
- `foreclosure`, `pre_purchase` — `Yes` or `No` for the counseling the agency gives.
- `specialty` — `SENIOR` or blank.
- `id` — a number on most rows. The source does not define it.
- `field` — null on every row.

## Data quality & usage notes

`neighborhood_resources` lists the same agencies with more columns.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT agency, street_address
FROM read_parquet(getvariable('base') || '/health_human_services/housing_counseling_agencies/housing_counseling_agencies.parquet')
WHERE specialty = 'SENIOR';
```

## Versions

`housing_counseling_agencies.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/housing-counseling-agencies/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
