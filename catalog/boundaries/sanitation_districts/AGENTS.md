# AGENTS.md — Sanitation Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of city sanitation districts. Collection areas are subdivisions of districts. This collection mirrors the `Sanitation_Districts` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/sanitation_districts/sanitation_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `sandis` — the district code, such as `1A`, `4G`, `6L`. It is unique. The leading digit is the sanitation area.

## Data quality & usage notes

The City states that collection areas subdivide districts and that districts group into sanitation areas. `sanitation_districts_arc` holds the edges of the same districts as lines.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT sandis
FROM read_parquet(getvariable('base') || '/boundaries/sanitation_districts/sanitation_districts.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1635, 39.9526));
```

## Versions

`sanitation_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/sanitation-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
