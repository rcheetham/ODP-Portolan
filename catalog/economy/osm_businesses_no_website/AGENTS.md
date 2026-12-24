# AGENTS.md — OpenStreetMap Businesses with No Website

Guidance for AI agents and LLMs working with this collection.

## Overview

Named businesses mapped by OpenStreetMap volunteers inside the Philadelphia city boundary that have no website in OpenStreetMap. Get A List Of builds the list from OpenStreetMap.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/osm_businesses_no_website/osm_businesses_no_website.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`osm_businesses_no_website.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is every four weeks ([source](https://opendataphilly.org/datasets/osm-business-lists/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
