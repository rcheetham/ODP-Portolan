# AGENTS.md — Highway Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Please note that the dataset below is a snapshot of data captured at one time and does not receive regular updates. The Highway Districts dataset shows the boundaries of highway districts used for managing maintenance of roads. This collection mirrors the `Highway_Districts` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/highway_districts/highway_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `DISTRICT` — the Streets Department highway district, 1 to 6. It is unique.

## Data quality & usage notes

`highway_sections` and `highway_subsections` divide these districts.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT DISTRICT, round(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true)) / 27878400, 2) AS sq_mi
FROM read_parquet(getvariable('base') || '/transportation/highway_districts/highway_districts.parquet')
ORDER BY 1;
```

## Versions

`highway_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/highway-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
