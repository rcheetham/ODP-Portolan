# AGENTS.md — Complete Streets

Guidance for AI agents and LLMs working with this collection.

## Overview

The Complete Streets Layer combines the Street Types developed by the City Planning Commission’s Pedestrian and Bicycle Plan, with the Complete Streets Handbook of the Mayor’s Office of Transportation and Utilities. It allows developers, planners, engineers and community groups to easily identify their street type and associated pedestrian, bicycle and other travel priorities to be included during the planning of new streets or large developments.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/complete_streets/complete_streets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street segment, with its Complete Streets classification.

- `seg_id` — the street segment. A few values repeat. Almost all match `seg_id` in `street_centerline`.
- `stname`, `pre_dir`, `st_name`, `st_type` — the street name and its parts.
- `street_typ`, `combined_s` — the Complete Streets type, such as `City Neighborhood Street` or `Walkable Commercial Corridors`.
- `class`, `class1` — the functional class as a number and a label, such as `Collector Residential`.
- `speedlim` — the speed limit as text: `25`, `30` or `30 - 35`.
- `parking` — a one-letter code, mostly `Z`, `B` or `N`. The source does not define it.
- `recfacil`, `bikenetwor`, `recsign` — bicycle facilities, such as `Marked Shared Lane`. `bikenetwor` is `YES` or `Yes`.
- `sidewlk_wd`, `wlk_zn` — the sidewalk and walking zone widths, as text such as `Greater than or equal to 12 feet`.
- `surfawidth` — `0` on most rows.
- `phase2_sid`, `sidewalk_i` — sidewalk inventory fields. `phase2_sid` holds `<Null>` on some rows.
- `fnode`, `tnode`, `stcl2`, `stcl2_id` — network fields from the source.
- `length`, `length_mil` — the length in feet and in miles.

## Data quality & usage notes

Compare `bikenetwor` in upper case. Treat `<Null>` as null.

## Example queries

Miles by Complete Streets type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT street_typ, round(sum(length_mil), 1) AS miles
FROM read_parquet(getvariable('base') || '/transportation/complete_streets/complete_streets.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`complete_streets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/complete-streets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
