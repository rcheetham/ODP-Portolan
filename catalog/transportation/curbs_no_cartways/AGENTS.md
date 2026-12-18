# AGENTS.md — Curbs (polygons without cartways)

Guidance for AI agents and LLMs working with this collection.

## Overview

This data includes curb edges with cartways and curb edges without cartways to represent travelways within the City of Philadelphia and it aids in placement of street centerline. This collection mirrors the `Curbs_No_Cartways` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/curbs_no_cartways/curbs_no_cartways.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one curb polygon with `FCODE` `9999`.

- `CP_ID` — the polygon. It is unique, and it matches `cp_id` in `curbs` where `fcode` is `9999` on every row.
- `FCODE` — `9999` on every row.
- `ELEV_1`, `ELEV_2`, `ELEV_3` — elevation codes, as in `curbs`.
- `UPDATE_` — the last edit. Null on most rows.
- `CURBS_POLY`, `CURBS_PO_1`, `ADD_DATE`, `CHG_SRC` — null on every row.

## Example queries

The largest blocks:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT CP_ID, round(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true)) / 43560, 2) AS acres
FROM read_parquet(getvariable('base') || '/transportation/curbs_no_cartways/curbs_no_cartways.parquet')
ORDER BY 2 DESC LIMIT 5;
```

## Versions

`curbs_no_cartways.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is quarterly ([source](https://opendataphilly.org/datasets/curbs/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
