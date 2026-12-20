# AGENTS.md — Large Building Energy Benchmarking Data (not reported 2019)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `Properties_Not_Reported_2019` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_not_reported_2019/energy_benchmarking_not_reported_2019.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one property that had to report its energy use for that year and did not.

- `STREET_ADDRESS` — such as `2275 BRIDGE ST`, `1 BROWN ST` or `100 N 17TH ST`.
- `OPA_NUMBER` — from `771512600` to `888570101`. Null on some rows.
- `OPA_SQUARE_FOOTAGE` — from `10248` to `1450008`.
- `X_COORD` — from `-75.2541` to `-74.9667`.
- `Y_COORD` — from `39.8852` to `40.1292`.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

`OPA_SQUARE_FOOTAGE` is text, and some rows hold `-`. Some rows have no coordinates.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_not_reported_2019/energy_benchmarking_not_reported_2019.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_not_reported_2019.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
