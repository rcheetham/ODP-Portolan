# AGENTS.md — Census Block Groups (2000)

Guidance for AI agents and LLMs working with this collection.

## Overview

U.S. Census Bureau census block groups for the 2000 decennial census within Philadelphia, for matching census and American Community Survey data to geography. These boundaries can change every ten years when the decennial census is conducted.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/census_block_groups_2000/census_block_groups_2000.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `STFID` — the 12-digit Census GEOID for the block group.
- `TRACT`, `GROUP_` — the 6-digit tract code and the block group digit.
- `AREA_`, `PERIMETER` — from the publisher's source coverage. The unit is not documented.
- `CGRP00_`, `CGRP00_ID`, `ID` — internal ids from the source coverage.

## Data quality & usage notes

Block groups nest inside tracts. `left(STFID, 11)` joins to `census_tracts_2000.STFID`.

## Example queries

Block groups per 2000 tract:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT left(STFID, 11) AS tract, count(*) AS block_groups
FROM read_parquet(getvariable('base') || '/boundaries/census_block_groups_2000/census_block_groups_2000.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`census_block_groups_2000.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-block-groups/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
