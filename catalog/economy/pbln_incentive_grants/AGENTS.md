# AGENTS.md — Philadelphia Business Lending Network Incentive Grant Program

Guidance for AI agents and LLMs working with this collection.

## Overview

Philadelphia Business Lending Network (PBLN) Incentive Grant Program is an initiative to enable undercapitalized business owners to get a loan for business startup, growth, or purchase of commercial property. This program builds on the innovative Philadelphia Business Lending Network to provide additional funds in the form of grants to qualifying low-to-moderate income small businesses who obtain loans through the members of Philadelphia Business Lending Network.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/pbln_incentive_grants/pbln_incentive_grants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pbln_incentive_grants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pbln-program-grants/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
