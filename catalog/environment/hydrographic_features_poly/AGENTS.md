# AGENTS.md — Hydrology (areas)

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of surface water features (rivers, creeks, ponds, reservoirs) and water beneath city bridges and adjacent to city borders. Separate files are available for each waterbody (and watershed) in KML form, or as a whole in Shapefile form. This collection mirrors the `Hydrographic_Features_Poly` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/hydrographic_features_poly/hydrographic_features_poly.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

`hydrographic_features_poly.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/hydrology/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
