# AGENTS.md — Hydrology (lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of surface water features (rivers, creeks, ponds, reservoirs) and water beneath city bridges and adjacent to city borders. Separate files are available for each waterbody (and watershed) in KML form, or as a whole in Shapefile form. This collection mirrors the `Hydrographic_Features_Arc` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/hydrographic_features_arc/hydrographic_features_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one stream reach from the Philadelphia Water Department hydrology layer. It covers the watersheds beyond the city limits.

- `creek_name` — the stream, such as `Pennypack Creek` or `Pennypack Creek, unnamed trib`.
- `muni`, `county` — the municipality and county, such as `Abington township`.
- `watershed` — a short code, such as `Ppk`, `Wiss` or `Poq`, and some full names.
- `subshed` — the subwatershed.
- `segment_id`, `reach_id` — reach codes. `U` and empty strings occur on many rows.
- `inf1` to `inf4`, `inf_id` — infrastructure, such as `Culverted` or `Bridge`.
- `mon_id` — the monitoring site. Most values match `site_id` in `pwd_stream_sampling_locations`.
- `gnis_name`, `gnis_id` — the USGS name and identifier, on some rows.
- `order_shreve`, `order_strahler` — stream order.
- `rivermile` — the distance along the stream, in miles.
- `restoration_id`, `ureachid`, `facilityid`, `source`, `editor`, `edit_date`, `notes`, `label` — editing and project fields. Some hold `<Null>`.

## Data quality & usage notes

- Filter on `county = 'Philadelphia County'` for the reaches inside the city.
- One row has no geometry.

## Example queries

Miles of stream by watershed in Philadelphia:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT watershed, round(sum(ST_Length(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true))) / 5280, 1) AS miles
FROM read_parquet(getvariable('base') || '/environment/hydrographic_features_arc/hydrographic_features_arc.parquet')
WHERE county = 'Philadelphia County' AND geometry IS NOT NULL
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`hydrographic_features_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/hydrology/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
