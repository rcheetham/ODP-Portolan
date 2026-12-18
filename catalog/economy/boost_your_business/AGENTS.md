# AGENTS.md — Boost Your Business Program

Guidance for AI agents and LLMs working with this collection.

## Overview

The City of Philadelphia is launching Boost Your Business, a fund for equitable business growth. Businesses owned by people of color face unique barriers in accessing resources and opportunities, which was only worsened by the COVID-19 pandemic.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/boost_your_business/boost_your_business.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `user_business_name`, `user_business_address` — the grantee and its street address. Each is unique.
- `user_zip_code` — the ZIP Code, stored as a decimal number such as `19131.0`.
- `user_application_approval_date` — holds only two values, one per round of the program.
- `user_grant_amount` — the same amount on every row.
- `user_fund_type` — `General Fund` on every row.
- `fiscal_year` — the City fiscal year of the round, `2023` or `2025`.

## Data quality & usage notes

Cast `user_zip_code` to an integer before a join to a text ZIP Code column. The point is the geocoded business address.

## Example queries

Grants per round:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT fiscal_year, count(*) AS grants
FROM read_parquet(getvariable('base') || '/economy/boost_your_business/boost_your_business.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`boost_your_business.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/boost-business/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
