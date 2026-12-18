# AGENTS.md — Quality Jobs Program

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset reflects the recipients, award amounts, and business sites for grant money disbursed by the PIDC and the Philadelphia Department of Commerce for the Quality Jobs Grant Program. Eligible for-profit businesses are awarded for their efforts to create new quality jobs with benefits for Philadelphia residents.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/quality_jobs_program/quality_jobs_program.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `business_name`, `business_address`, `zip_code` — the employer and its location. A business can have more than one row.
- `grant_amount` — the payment in dollars.
- `disbursement_date` — when the payment was made.
- `fiscal_year` — text, such as `FY26`.

## Data quality & usage notes

One row is one payment, not one business. Group by `business_name` for totals per business.

## Example queries

Businesses with the most payments:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT business_name, count(*) AS payments, sum(grant_amount) AS dollars
FROM read_parquet(getvariable('base') || '/economy/quality_jobs_program/quality_jobs_program.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`quality_jobs_program.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/quality-jobs-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
