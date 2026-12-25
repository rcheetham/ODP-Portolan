# AGENTS.md — Public School Catchment Areas, Elementary School

Guidance for AI agents and LLMs working with this collection.

## Overview

Catchment areas of the School District of Philadelphia's elementary schools for the current school year. A catchment is the area whose students the school serves by address.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/education/sdp_catchments_es/sdp_catchments_es.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`sdp_catchments_es.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is yearly, for each school year (July to June) ([source](https://opendataphilly.org/datasets/sdp-school-catchment-areas/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
