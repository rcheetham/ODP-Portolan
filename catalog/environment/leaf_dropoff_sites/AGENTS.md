# AGENTS.md — Leaf Dropoff Sites

Guidance for AI agents and LLMs working with this collection.

## Overview

Bagged leaf dropoff locations operated by the Streets Department during 7-week period in autumn.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/leaf_dropoff_sites/leaf_dropoff_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `drop_off_location` — the site, such as `52nd St & Pine St.`. `arc_single_line_input` is the geocoder input.
- `time`, `dates`, `exceptions` — the same hours, dates and closed days on every row.
- `gis_streets_leaf_dropoff_sites_`, `area` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT drop_off_location, dates, exceptions
FROM read_parquet(getvariable('base') || '/environment/leaf_dropoff_sites/leaf_dropoff_sites.parquet')
ORDER BY 1;
```

## Versions

`leaf_dropoff_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/leaf-dropoff-sites/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
