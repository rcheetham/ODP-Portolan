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

## Versions

`creal_loans.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/creal-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
