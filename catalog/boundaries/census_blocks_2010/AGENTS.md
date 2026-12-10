# AGENTS.md — Census Blocks (2010)

Guidance for AI agents and LLMs working with this collection.

## Overview

U.S. Census Bureau census blocks for the 2010 decennial census within Philadelphia, for matching census and American Community Survey data to geography. The publisher altered this block map to align with the City's street centerline. These boundaries can change every ten years when the decennial census is conducted.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/census_blocks_2010/census_blocks_2010.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`census_blocks_2010.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-blocks/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
