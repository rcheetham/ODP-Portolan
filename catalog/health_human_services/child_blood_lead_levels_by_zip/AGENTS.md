# AGENTS.md — Philadelphia Child Blood Lead Levels (by ZIP Code)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset includes the number of newly identified (incident) children with blood lead levels (BLL) ≥5 µg/dL, the number of children screened, and the percent of children screened with BLLs ≥5 µg/dL. The ZIP code data is for 2015 and the census tract data is for 2013-2015. This collection mirrors the `child_blood_lead_levels_by_zip` table of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/child_blood_lead_levels_by_zip/child_blood_lead_levels_by_zip.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row counts the children screened for lead and the children with a blood lead level of 5 µg/dL or more. Each row is one ZIP code. `data_redacted` is `True` where the counts are suppressed.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `zip_code` — unique on every row, such as `19102`.
- `data_redacted` — one of `False` or `True`. `False` is most rows.
- `num_bll_5plus` — from `0` to `173`. Null on some rows.
- `num_screen` — unique on every row, such as `51`.
- `perc_5plus` — from `0` to `9.2`. Null on some rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon.

## Example queries

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "zip_code", "data_redacted", "num_bll_5plus", "num_screen"
FROM read_parquet(getvariable('base') || '/health_human_services/child_blood_lead_levels_by_zip/child_blood_lead_levels_by_zip.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`child_blood_lead_levels_by_zip.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-child-blood-lead-levels/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
