# AGENTS.md — Political Wards

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of the wards (political units) of Philadelphia, developed by the Office of the City Commissioners. Each ward contains no fewer than 10 and no more than 50 divisions.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/political_wards/political_wards.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`political_wards.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/political-wards/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
