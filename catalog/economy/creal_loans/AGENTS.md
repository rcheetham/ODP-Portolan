# AGENTS.md — CREAL Loan Program

Guidance for AI agents and LLMs working with this collection.

## Overview

Commercial Real Estate Acquisition Loan Program (CREAL) is a City of Philadelphia program administered through a CDFI, currently the Women's Opportunities Resource Center (WORC). This program is designed to assist undercapitalized business owners in securing loans to purchase commercial spaces for their operations.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/creal_loans/creal_loans.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `business_name`, `business_address`, `zip_code` — the borrower and its location. Name case varies, and some names end with a space.
- `grant_amount` — the loan amount in dollars. The source names the column `grant_amount`.
- `disbursement_date`, `fiscal_year` — when the loan was paid out.

## Data quality & usage notes

Trim `business_name` before you compare it.

## Example queries

Loans per fiscal year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT fiscal_year, count(*) AS loans, sum(grant_amount) AS dollars
FROM read_parquet(getvariable('base') || '/economy/creal_loans/creal_loans.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`creal_loans.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/creal-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
