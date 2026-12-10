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

## Schema & field notes

- `GEOID10` — the 15-digit Census GEOID: the tract GEOID then the 4-digit block `BLOCKCE10`. The first digit of the block is the block group.
- `ALAND10`, `AWATER10` — land and water area in square metres. Some blocks are all water, with `ALAND10` of zero.
- `UR10`, `UACE10` — blank on every row.
- `SHAPE_LENG` — perimeter from the publisher's projected data.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

The publisher altered this block map to align with the City's street centerline, so the shapes differ slightly from the Census TIGER files. Join on `GEOID10`, not by geometry, when you attach census counts.

## Example queries

Blocks per block group, built from the GEOID:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT left(GEOID10, 12) AS block_group, count(*) AS blocks
FROM read_parquet(getvariable('base') || '/boundaries/census_blocks_2010/census_blocks_2010.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`census_blocks_2010.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-blocks/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
