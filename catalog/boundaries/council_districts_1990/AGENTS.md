# AGENTS.md — City Council Districts (1990)

Guidance for AI agents and LLMs working with this collection.

## Overview

Philadelphia City Council district boundaries as the city publishes them for 1990. The current districts are in `council_districts_2024`.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/council_districts_1990/council_districts_1990.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `district` — district number as a small **integer**, 1 through 10.
- `area`, `perimeter` — from the publisher's original projected data. The unit is not documented.
- `gis_planning_council_districts_` — null on every row.
- `cnclcur_`, `cnclcur_id` — internal ids from the source coverage.
- `Shape__Area`, `Shape__Length` — the publisher's values, which do not agree with `area`. Measure from `geometry` instead.

## Data quality & usage notes

Each council vintage names its district column differently. See `council_districts_2016`.

## Example queries

Districts with their area in square miles:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT district, round(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true)) / 27878400, 2) AS sq_mi
FROM read_parquet(getvariable('base') || '/boundaries/council_districts_1990/council_districts_1990.parquet')
ORDER BY district;
```

## Versions

`council_districts_1990.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/city-council-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
