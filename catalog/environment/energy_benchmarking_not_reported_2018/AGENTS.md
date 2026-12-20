# AGENTS.md — Large Building Energy Benchmarking Data (not reported 2018)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `Properties_Not_Reported_2018` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_not_reported_2018/energy_benchmarking_not_reported_2018.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one property that had to report its energy use for that year and did not.

- `ADDRESS` — such as `1419A-27 ARCH ST`, `100 N 17TH ST` or `1000 W TABOR RD`.
- `OPA_NUMBER` — such as `884226000`, `771032100` or `771613100`.
- `OPA_SQUARE_FOOTAGE` — such as `-`, `50000` or `100000`.
- `X_COORD` — from `-75.2506` to `-74.9675`. Null on some rows.
- `Y_COORD` — from `39.8856` to `40.1292`. Null on some rows.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.
Some rows have no geometry.

`OPA_SQUARE_FOOTAGE` is text, and some rows hold `-`. Some rows have no coordinates.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_not_reported_2018/energy_benchmarking_not_reported_2018.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_not_reported_2018.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
