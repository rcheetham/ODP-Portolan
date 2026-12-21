# AGENTS.md — Exterior Violation Cleanups

Guidance for AI agents and LLMs working with this collection.

## Overview

Dates and locations of when lots were cleaned (removing weeds, debris, etc.) through the City of Philadelphia's Community Life Improvement Program.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/exterior_violation_cleanups/exterior_violation_cleanups.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one lot that the Community Life Improvement Program inspected or cleaned. `inspection` and `abatement` are the dates of those steps.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `id` — unique on every row, such as `1`.
- `address` — such as `1318 GILHAM ST`, `1857 E WENSLEY ST` or `3316 RYAN AVE`.
- `zip` — from `0` to `61`.
- `inspection` — from 2012 to 2013.
- `abatement` — from 2012 to 2014. Null on most rows.
- `descriptio` — such as `overgrown`, `high grass trash` or `trash`.
- `lat` — from `39.9228` to `40.1321`.
- `lng` — from `-75.2485` to `-74.9649`.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

`zip` runs from `0` to `61`. It is not a ZIP code.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/property/exterior_violation_cleanups/exterior_violation_cleanups.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`exterior_violation_cleanups.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/exterior-violation-cleanups/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
