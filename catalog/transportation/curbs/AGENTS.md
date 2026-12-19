# AGENTS.md — Curbs (polygons)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data includes curb edges with cartways and curb edges without cartways to represent travelways within the City of Philadelphia and it aids in placement of street centerline. This collection mirrors the `Curbs` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/curbs/curbs.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one curb polygon.

- `cp_id` — the polygon. `0` repeats on some rows. Other values are unique.
- `fcode` — a feature code. `9999` is on most rows. The rows with `9999` are the polygons in `curbs_no_cartways`.
- `elev_1`, `elev_2`, `elev_3` — integer elevation codes. `0` is on most rows. The City metadata catalog defines them as a first-, second- and third-level elevated travelway.
- `update_` — the last edit. Null on most rows, and some values are `1899-12-30`, an empty date.
- `curbs_poly_`, `curbs_poly_id`, `add_date`, `chg_src` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT fcode, count(*) AS polygons
FROM read_parquet(getvariable('base') || '/transportation/curbs/curbs.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`curbs.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is quarterly ([source](https://opendataphilly.org/datasets/curbs/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
