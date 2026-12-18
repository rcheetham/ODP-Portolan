# AGENTS.md — PHL Made Grant Program

Guidance for AI agents and LLMs working with this collection.

## Overview

The purpose of this grant program is to support and encourage the growth of manufacturing companies located in Philadelphia and to promote innovation in the industry. The program is open to all eligible manufacturing companies in the city.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/phl_made_grants/phl_made_grants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `business_name`, `business_address`, `zip_code` — the manufacturer and its location.
- `grant_amount` — the grant in dollars.
- `disbursement_date`, `fiscal_year` — when the grant was paid. Null on one row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT fiscal_year, count(*) AS grants, sum(grant_amount) AS dollars
FROM read_parquet(getvariable('base') || '/economy/phl_made_grants/phl_made_grants.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`phl_made_grants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/phl-made-grant-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
