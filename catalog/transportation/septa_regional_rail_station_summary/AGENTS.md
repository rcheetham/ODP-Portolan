# AGENTS.md — SEPTA Regional Rail Station Summary

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA describes this file as "a snapshot of Regional Rail ridership across various stations from 2017 to 2024". SEPTA's Traffic Department counts riders by hand every other year, on one representative weekday, Saturday and Sunday. SEPTA collected no data in 2020 or 2021. The 2024 figures are estimates from the 2023 census, adjusted with 2024 revenue trends.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_regional_rail_station_summary/septa_regional_rail_station_summary.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`septa_regional_rail_station_summary.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is every six months ([source](https://opendataphilly.org/datasets/septa-ridership-statistics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
