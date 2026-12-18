# AGENTS.md — Sharps Drop Boxes

Guidance for AI agents and LLMs working with this collection.

## Overview

This point layer contains the locations of sharps (needle) drop boxes in the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/sharps_drop_boxes/sharps_drop_boxes.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `service_pr` — `SHARPS (NEEDLE) DROPBOX` or `SHARPS (NEEDLE) WALL UNIT`.
- `address`, `location_d`, `zip_code` — the location. `location_d` names the place, such as `Kensington Co-Op`.
- `site_name`, `sub_name` — a single space or null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT service_pr, zip_code, count(*) AS boxes
FROM read_parquet(getvariable('base') || '/health_human_services/sharps_drop_boxes/sharps_drop_boxes.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

`sharps_drop_boxes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/sharps-drop-boxes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
