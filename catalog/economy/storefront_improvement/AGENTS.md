# AGENTS.md — Storefront Improvement Program Grants Disbursed

Guidance for AI agents and LLMs working with this collection.

## Overview

This data set reflects the recipients, award amounts, and project sites for grant money disbursed by the Philadelphia Commerce Department for the Storefront Improvement Program whereby businesses are provided the funds to improve the exterior of their storefront. This collection mirrors the `Storefront_Improvement` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/storefront_improvement/storefront_improvement.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `user_business_name` — the grantee. Some values are placeholders: `Anonymous`, `TBD`, `Vacant` or `unavailable`.
- `user_business_address`, `zip_code` — the storefront location.
- `user_project_cost` — the project cost in dollars. Some rows are `0.0`.
- `user_grant_amount` — the grant in dollars.
- `user_invoice_approval_date`, `fiscal_year` — when the City approved the invoice. The years run from fiscal year 2010.

## Data quality & usage notes

`hex_storefront_improvement` counts these grants by H3 cell.

## Example queries

Grants and dollars by fiscal year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT fiscal_year, count(*) AS grants, round(sum(user_grant_amount)) AS dollars
FROM read_parquet(getvariable('base') || '/economy/storefront_improvement/storefront_improvement.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`storefront_improvement.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/storefront-improvement-program-grants-disbursed/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
