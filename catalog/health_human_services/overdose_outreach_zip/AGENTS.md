# AGENTS.md — Overdose deaths and outreach by ZIP code

Guidance for AI agents and LLMs working with this collection.

## Overview

Overdose deaths and Opioid Response Unit canvasing by ZIP code. ZIP codes with 0 overdose deaths represent a value of less than 10 but are suppressed for privacy reasons.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/overdose_outreach_zip/overdose_outreach_zip.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`overdose_outreach_zip.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/phillystat360-overdose-deaths-by-zip/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
