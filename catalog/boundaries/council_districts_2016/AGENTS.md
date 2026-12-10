# AGENTS.md — City Council Districts (2016)

Guidance for AI agents and LLMs working with this collection.

## Overview

Philadelphia City Council district boundaries as the city publishes them for 2016. The current districts are in `council_districts_2024`.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/council_districts_2016/council_districts_2016.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `DISTRICT` — district number as a **string**, `"1"` through `"10"`.
- `ID` — holds `0` on every row. Ignore it.

## Data quality & usage notes

These lines preceded the 2024 redistricting. Each council vintage names its district column differently: `DISTRICT` here, `DIST_NUM` in 2000, `district` (an integer) in 1990, and `district` (a string) in 2024.

## Example queries

Districts in numeric order:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT DISTRICT FROM read_parquet(getvariable('base') || '/boundaries/council_districts_2016/council_districts_2016.parquet')
ORDER BY DISTRICT::INT;
```

## Versions

`council_districts_2016.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/city-council-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
