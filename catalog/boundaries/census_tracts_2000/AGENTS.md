# AGENTS.md — Census Tracts (2000)

Guidance for AI agents and LLMs working with this collection.

## Overview

U.S. Census Bureau census tracts for the 2000 decennial census within Philadelphia, for matching census and American Community Survey data to geography. The publisher adjusted them to the City's Standard Boundary Format. These boundaries can change every ten years when the decennial census is conducted.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/census_tracts_2000/census_tracts_2000.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `STFID` — the 11-digit Census GEOID, `42101` then the 6-digit `TRACT`. Join 2000 census data on it.
- `TEXTNUM` — the tract number as people write it.
- `ID` — not unique. Do not use it as a key.
- `LOGRECNO` — the Census summary-file logical record number.

## Data quality & usage notes

A 2000 tract and a 2010 tract with the same `TRACT` code can have different shapes. Use the vintage that matches the census data you join.

## Example queries

Tracts whose 2000 code also exists in 2010:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS tracts_2000, count(t10.GEOID10) AS same_code_in_2010
FROM read_parquet(getvariable('base') || '/boundaries/census_tracts_2000/census_tracts_2000.parquet') t00
LEFT JOIN read_parquet(getvariable('base') || '/boundaries/census_tracts_2010/census_tracts_2010.parquet') t10 ON t10.GEOID10 = t00.STFID;
```

## Versions

`census_tracts_2000.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-tracts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
