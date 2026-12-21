# AGENTS.md — PA Tornadoes, 1950-2004

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes location touchdown points and corresponding dates of Tornadoes in Pennsylvania from 1950 to 2004, according to the National Weather Service's Storm Prediction Center (SPC). Data originates from the Severe Thunderstorm Database and the National Oceanic and Atmosphere Administration Storm Data publication.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pa_tornadoes_1950_2004/pa_tornadoes_1950_2004.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`pa_tornadoes_1950_2004.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-noaa-tornadoes-1950-2004/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
