# AGENTS.md — PPR Hydration Stations

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of hydration station and water fountains on or near Philadelphia Parks and Recreation (PPR) assets.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_hydration_stations/ppr_hydration_stations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `amenity_name`, `park_name` — the station and its park.
- `station_type` — `FOUNTAIN` or `HYDRATION`, and one `Fountain`.
- `location` — `INDOOR` or `OUTDOOR`.
- `display_type` — `ALL` or `PARKS`.
- `display_label` — empty on most rows.
- `comments` — such as `Installed 2026`.
- `data_source` — null on every row.

## Data quality & usage notes

Compare `station_type` in upper case.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT upper(station_type) AS type, location, count(*) AS stations
FROM read_parquet(getvariable('base') || '/environment/ppr_hydration_stations/ppr_hydration_stations.parquet')
GROUP BY 1, 2;
```

## Versions

`ppr_hydration_stations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-hydration-stations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
