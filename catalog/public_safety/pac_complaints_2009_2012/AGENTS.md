# AGENTS.md — 2009-2012 Police Advisory Commission Complaints

Guidance for AI agents and LLMs working with this collection.

## Overview

If looking for current information, please use the https://opendataphilly.org/datasets/complaints-against-police/. The datasets below show historical information about Complaints filed with the Police Advisory Commission, when it was in operation, against Philadelphia Police officers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/pac_complaints_2009_2012/pac_complaints_2009_2012.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pac_complaints_2009_2012.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is never ([source](https://opendataphilly.org/datasets/2009-2012-police-advisory-commission-complaints/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
