# AGENTS.md — PhillyRising Boundaries

Guidance for AI agents and LLMs working with this collection.

## Overview

The boundaries of the four designated pilot areas included in the Philly Rising program. Philly Rising focuses on areas with chronic quality of life concerns and works with residents and community groups to address neighborhood issues.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/phillyrising_boundaries/phillyrising_boundaries.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `SITE_NAME` — the neighborhood name. It is unique.
- `CATEGORY` — `Active PhillyRising Neighborhood` or `PhillyRising 2.0 Neighborhood`.
- `DIVISION`, `DISTRICT` — the police division and district, such as `Central` and `22nd`. `DISTRICT_2` repeats `DISTRICT` on all rows but one.
- `BOUNDARIES` — the bounding streets as text, such as `10th to 6th/York to Lehigh`.
- `DESIGNATED` — always `Y`. `ID` is `0` on several rows, so it is not a key.

## Data quality & usage notes

`DIVISION` spells some names two ways: `SouthWest` and `Southwest`, `NorthWest` and `Northwest`. Compare with `lower(DIVISION)`.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT lower(DIVISION) AS division, count(*) AS neighborhoods
FROM read_parquet(getvariable('base') || '/boundaries/phillyrising_boundaries/phillyrising_boundaries.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`phillyrising_boundaries.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philly-rising-boundaries/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
