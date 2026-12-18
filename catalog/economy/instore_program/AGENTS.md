# AGENTS.md — InStore Forgivable Loan Program

Guidance for AI agents and LLMs working with this collection.

## Overview

Contains information about the applicant, business, project, and costs. Used for tracking completed projects; including tracking amounts paid.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/instore_program/instore_program.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `user_business_name`, `user_business_address`, `zip_code` — the grantee and its location.
- `user_project_cost` — the total project cost in dollars. Some rows are `0.0`.
- `user_grant_amount` — the InStore grant in dollars.
- `user_application_approval_date`, `fiscal_year` — when the grant was approved. The years run from fiscal year 2014.

## Data quality & usage notes

A project cost of zero means that the cost is not recorded. Exclude those rows before you compute the share of cost that the grant paid.

## Example queries

Grant share of project cost by fiscal year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT fiscal_year, count(*) AS grants,
       round(sum(user_grant_amount) / sum(user_project_cost), 3) AS grant_share
FROM read_parquet(getvariable('base') || '/economy/instore_program/instore_program.parquet')
WHERE user_project_cost > 0
GROUP BY 1 ORDER BY 1;
```

## Versions

`instore_program.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/instore-forgivable-loan-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
