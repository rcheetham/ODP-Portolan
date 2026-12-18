# AGENTS.md — Neighborhood Funding Stream Program

Guidance for AI agents and LLMs working with this collection.

## Overview

This data reflects the businesses that received grant funding through the Neighborhood Funding Stream Program. The program is administered and funded by the Philadelphia Department of Commerce to support businesses.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/neighborhood_funding_stream/neighborhood_funding_stream.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `grant_name` — `Business Assistance Grant` or `Special Project Grant`.
- `business_name`, `business_address`, `zip_code` — the grantee and its location.
- `grant_amount` — the grant in dollars.
- `application_approval_date` — when the grant was approved.
- `fiscal_year` — text, `FY25` or `FY26`.

## Data quality & usage notes

`fiscal_year` is text here but an integer in most other Commerce grant tables. Cast before you combine them.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT grant_name, count(*) AS grants, sum(grant_amount) AS dollars
FROM read_parquet(getvariable('base') || '/economy/neighborhood_funding_stream/neighborhood_funding_stream.parquet')
GROUP BY 1;
```

## Versions

`neighborhood_funding_stream.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/neighborhood-dunding-atream-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
