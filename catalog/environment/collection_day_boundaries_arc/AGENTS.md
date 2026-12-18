# AGENTS.md — Sanitation Collection Day Boundary (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

The data is used to determine the day of sanitation collection (rubbish and recycling) for a given location and set of households in the City of Philadelphia. The file is also used to aggregate data such as households, tonnage, and mileage. This collection mirrors the `Rubbish_Recyc_Coll_Bnd_Arcs` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/collection_day_boundaries_arc/collection_day_boundaries_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`collection_day_boundaries_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/sanitation-collection-day-boundary/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
