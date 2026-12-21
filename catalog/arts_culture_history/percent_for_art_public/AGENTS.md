# AGENTS.md — Percent for Art Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations and basic information on public art that is part of the Percent for Art program. Updated as needed.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/percent_for_art_public/percent_for_art_public.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one work of public art under the Percent for Art program. The geometry is the parcel or site that holds the work, not a point.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `p4a_id` — unique on every row, such as `1`.
- `image` — such as `No image available`.
- `status` — one of `Active`, `Inaccessible` or `In Progress`. `Active` is most rows.
- `artist` — such as `Kimmelman, Harold`, `Ray, Christopher T.` or `Blai, Boris`.
- `title` — such as `Mural`, `TBD` or `Title Unknown`.
- `date_` — such as `1976`, `1974` or `1975`. Null on some rows.
- `location_name` — such as `<Null>`, `Townhouses` or `University City Science Center`.
- `address` — such as `2001 Hamilton St, Philadelphia, PA 19130`, `100 S Independence Mall W` or `1913 N Broad St`. Null on some rows.
- `location_note` — such as `19th Street and Girard Avenue`, `20th & Hamilton Streets` or `20th and Hamilton Streets`. Null on some rows.
- `medium` — such as `Metal, bronze`, `Medium Unknown` or `Medium unknown`. Null on some rows.
- `neighborhood` — such as `Center City: Society Hill`, `Center City: Washington Square West` or `Poplar`.
- `google_streetview_link` — such as `N/A`. `N/A` is most rows.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is multipolygon.

## Example queries

Rows per `status`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "status", count(*) AS n
FROM read_parquet(getvariable('base') || '/arts_culture_history/percent_for_art_public/percent_for_art_public.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/arts_culture_history/percent_for_art_public/percent_for_art_public.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`percent_for_art_public.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/percent-for-art-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
