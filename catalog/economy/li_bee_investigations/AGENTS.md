# AGENTS.md — Licenses and Inspections BEE Case Investigations

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains details and locations related to investigations conducted by the Business Education and Enforcement (BEE) Program, a program run by the Department of Licenses and Inspections Quality of Life and the Commerce Department. The program educates businesses on the law, ensures the businesses have the proper licenses and permits, and tells the businesses to fix any issues that are not meeting the standards required in Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_bee_investigations/li_bee_investigations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`li_bee_investigations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-bee-investigations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
