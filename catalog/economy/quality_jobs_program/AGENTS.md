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

## Versions

`quality_jobs_program.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/quality-jobs-program/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
