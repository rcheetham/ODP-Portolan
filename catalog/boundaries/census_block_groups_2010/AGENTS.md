# AGENTS.md — Census Block Groups (2010)

Guidance for AI agents and LLMs working with this collection.

## Overview

U.S. Census Bureau census block groups for the 2010 decennial census within Philadelphia, for matching census and American Community Survey data to geography. These boundaries can change every ten years when the decennial census is conducted.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/census_block_groups_2010/census_block_groups_2010.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `GEOID10` — the 12-digit Census GEOID: the tract GEOID, then the block group digit `BLKGRPCE10`.
- `TRACTCE10` — the 6-digit tract code. `'42101' || TRACTCE10` joins to `census_tracts_2010.GEOID10`.
- `ALAND10`, `AWATER10` — land and water area in square metres, from the Census Bureau.
- `INTPTLAT10`, `INTPTLON10` — the Census internal point, as signed strings such as `"+39.9115196"`.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

Block groups nest inside tracts.

## Example queries

Block groups per tract:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT '42101' || TRACTCE10 AS tract_geoid, count(*) AS block_groups
FROM read_parquet(getvariable('base') || '/boundaries/census_block_groups_2010/census_block_groups_2010.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`census_block_groups_2010.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-block-groups/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
