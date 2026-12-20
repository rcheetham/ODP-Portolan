# AGENTS.md — Large Building Energy Benchmarking Data (not reported 2023)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `properties_not_reported_2023` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_not_reported_2023/energy_benchmarking_not_reported_2023.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one property that had to report its energy use for that year and did not.

- `street_address` — such as `3820 N 2nd Street`, `7500 Rowland Ave` or `301 N 36th St`.
- `zip_code` — from `0` to `191521404`.
- `philadelphia_building_id` — from `0` to `8830000011`.
- `total_floor_area_bld_pk_ft2` — from `0` to `5874141`.
- `benchmarking_status` — one of `Failed`, `Exempt` or `Needs Improvement`. `Failed` is most rows.
- `y_lat` — such as `40.00924131` or `39.96020106`.
- `x_lon` — such as `-75.133183` or `-75.19382997`.
- `compliance_type` — `Required Compliance` on every row.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

`OPA_SQUARE_FOOTAGE` is text, and some rows hold `-`. Some rows have no coordinates.

## Example queries

Rows per `benchmarking_status`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "benchmarking_status", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_not_reported_2023/energy_benchmarking_not_reported_2023.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_not_reported_2023/energy_benchmarking_not_reported_2023.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_not_reported_2023.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
