# AGENTS.md — Catalyst Fund Grants

Guidance for AI agents and LLMs working with this collection.

## Overview

The Philadelphia Small Business Catalyst Fund is a program aimed at accelerating the growth of small businesses and entrepreneurs through grants, as well as business support and advisory services to ensure long-term success. The data represents businesses that have been awarded the grant thus far.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/catalyst_fund/catalyst_fund.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `business_name` — the grantee. It is unique.
- `business_address`, `zip_code` — the business location. Some `zip_code` values are outside Philadelphia, such as `19032`.
- `grant_amount` — the grant in dollars.
- `business_operating_model` — free text such as `Brick & Mortar` or `Mobile Service`, with variants such as `Barbershop`.
- `business_entity_type` — the legal form. The same form has more than one spelling, such as `Limited Liability Company` and `Limited Liability Company (LLC)`.
- `nacis_code` — a six-digit NAICS industry code. The column name is misspelled in the source.
- `nacis_code_description` — the industry name. Some values repeat the code, such as `621340 - Offices of Physical, ...`.
- `application_approval_date`, `fiscal_year` — when the grant was approved.

## Data quality & usage notes

Group by the first two digits of `nacis_code` for an industry sector. Do not group by `business_entity_type` without first folding its spelling variants.

## Example queries

Grants by NAICS sector:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT left(nacis_code::varchar, 2) AS sector, count(*) AS grants, sum(grant_amount) AS dollars
FROM read_parquet(getvariable('base') || '/economy/catalyst_fund/catalyst_fund.parquet')
GROUP BY 1 ORDER BY grants DESC LIMIT 5;
```

## Versions

`catalyst_fund.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/catalyst-fund-grants/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
