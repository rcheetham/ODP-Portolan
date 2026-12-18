# AGENTS.md — Zip Codes (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

The purpose of this dataset is to represent the Zip Code areas for the City of Philadelphia. The edges of Zip Codes are slightly modified for logical and cartographic purposes. This collection mirrors the `Zipcodes_Arc` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/zip_codes_arc/zip_codes_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `zip_left`, `zip_right` — the ZIP Code on each side of the line. `88888` marks the side outside the city. Every `City Boundary` line has it.
- `bordertype` — `Road`, `Hydrology`, `City Boundary`, `Rail` or `Other`.
- `code` — a ZIP Code, or `0` on many lines. It is not always the left or right ZIP Code.
- `seg_id`, `f_name` — the street centerline segment and street name the line follows. `0` and a blank name mean no street. Almost every nonzero `seg_id` joins to `street_centerline.seg_id`.

## Data quality & usage notes

A few lines are MultiLineStrings. The rest are LineStrings.

## Example queries

Lines on the city edge, by border type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT bordertype, count(*) AS lines
FROM read_parquet(getvariable('base') || '/boundaries/zip_codes_arc/zip_codes_arc.parquet')
WHERE zip_left = 88888 OR zip_right = 88888
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`zip_codes_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/zip-codes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
