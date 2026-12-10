# AGENTS.md — Census Blocks (2000)

Guidance for AI agents and LLMs working with this collection.

## Overview

U.S. Census Bureau census blocks for the 2000 decennial census within Philadelphia, for matching census and American Community Survey data to geography. The publisher altered this block map to align with the City's street centerline. These boundaries can change every ten years when the decennial census is conducted.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/census_blocks_2000/census_blocks_2000.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `STFID` — the 15-digit Census GEOID for the block. It is **not** unique: a few blocks appear twice.
- `TRACT2000`, `BLOCK2000` — the 6-digit tract and 4-digit block codes.
- `AREA`, `PERIMETER` — from the publisher's source coverage. The unit is not documented.
- `CBLK00_`, `CBLK00_ID`, `ID` — internal ids from the source coverage.

## Data quality & usage notes

Deduplicate on `STFID` before you join census counts, or the duplicated blocks count twice.

## Example queries

The duplicated block GEOIDs:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT STFID, count(*) AS n
FROM read_parquet(getvariable('base') || '/boundaries/census_blocks_2000/census_blocks_2000.parquet')
GROUP BY 1 HAVING count(*) > 1;
```

## Versions

`census_blocks_2000.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-blocks/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
