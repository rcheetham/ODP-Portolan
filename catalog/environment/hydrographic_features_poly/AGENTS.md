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

## Schema & field notes

One polygon is one surface water feature, such as a river, creek, pond or reservoir. The columns are the same as in `hydrographic_features_arc`.

- `creek_name`, `muni`, `county`, `watershed` — as in the line layer.
- `notes` — a single space or `m` on most rows.
- `rivermile` — `0.0` on every row.
- `order_shreve`, `order_strahler`, `label` — set on a few rows only.

## Example queries

Water area by county:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT county, round(sum(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true))) / 43560) AS acres
FROM read_parquet(getvariable('base') || '/environment/hydrographic_features_poly/hydrographic_features_poly.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`hydrographic_features_poly.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/hydrology/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
