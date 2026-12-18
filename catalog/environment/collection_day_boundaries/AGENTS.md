# AGENTS.md — Sanitation Collection Day Boundary

Guidance for AI agents and LLMs working with this collection.

## Overview

The data is used to determine the day of sanitation collection (rubbish and recycling) for a given location and set of households in the City of Philadelphia. The file is also used to aggregate data such as households, tonnage, and mileage. This collection mirrors the `Rubbish_Recyc_Coll_Bnd` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/collection_day_boundaries/collection_day_boundaries.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one trash collection area.

- `disday` — the sanitation district and the collection day, such as `2DMON`. It is unique. It equals `sandis || collday` on all rows but two.
- `sandis` — the sanitation district, such as `2D`. Every value matches `sandis` in `sanitation_districts`.
- `collday` — the collection day, `MON` to `FRI`. Two rows hold a single space.
- `secondary_rubbish_day` — a second day, on some rows.

## Example queries

The collection day at City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT disday, sandis, collday, secondary_rubbish_day
FROM read_parquet(getvariable('base') || '/environment/collection_day_boundaries/collection_day_boundaries.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`collection_day_boundaries.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/sanitation-collection-day-boundary/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
