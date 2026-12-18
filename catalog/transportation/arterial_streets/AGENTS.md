# AGENTS.md — Arterial Streets

Guidance for AI agents and LLMs working with this collection.

## Overview

The Arterial layer was developed to aid various city agencies with planning, organizing, and maintaining the streets of the City of Philadelphia. These agencies include PWD, PCPC, Police, BRT, Health, etc.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/arterial_streets/arterial_streets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`arterial_streets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/arterial-streets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
