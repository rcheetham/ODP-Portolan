# AGENTS.md — Census Tracts (1990)

Guidance for AI agents and LLMs working with this collection.

## Overview

U.S. Census Bureau census tracts for the 1990 decennial census within Philadelphia, for matching census and American Community Survey data to geography. The publisher adjusted them to the City's Standard Boundary Format. These boundaries can change every ten years when the decennial census is conducted.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/census_tracts_1990/census_tracts_1990.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `TRACT` — a 4-digit tract code such as `"0044"`. It is not the 6-digit form later vintages use.
- `TRACT_NUM`, `TRACT1` — the same tract number as an integer.
- `TRACTNUM`, `NUMBER_` — the same number as padded strings.
- `AREA`, `PERIMETER`, `H2O`, `DATE_` — from the publisher's source coverage. Their units and meaning are not documented.
- `STATE`, `COUNTY` — integers, `42` and `101`.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

The 1990 tract codes do not carry the state and county prefix that later vintages use.

## Example queries

Tracts in order:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT TRACT, TRACT_NUM FROM read_parquet(getvariable('base') || '/boundaries/census_tracts_1990/census_tracts_1990.parquet')
ORDER BY TRACT_NUM LIMIT 10;
```

## Versions

`census_tracts_1990.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is when the Census changes boundaries ([source](https://opendataphilly.org/datasets/census-tracts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
