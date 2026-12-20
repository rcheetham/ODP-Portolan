# AGENTS.md — Large Building Energy Benchmarking Data (reported 2018)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `Properties_Reported_2018` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_reported_2018/energy_benchmarking_reported_2018.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one property that reported its energy use to the City for that year under the building energy benchmarking law.

- `PORTFOLIO_MANAGER_ID` — from `16288` to `7773681`.
- `STREET_ADDRESS` — such as `9801 Frankford Avenue`, `5600 City Avenue` or `120 South 17th Street`.
- `PROPERTY_NAME` — such as `Auroras Encore LLC`, `1930 Chestnut` or `400 Walnut`.
- `OPA_ACCOUNT_NUM` — such as `Not Available`, `777509000` or `771020000`.
- `ZIP_CODE` — such as `19103`, `19104` or `19107`.
- `NUM_OF_BUILDINGS` — from `0` to `180`.
- `YEAR_BUILT` — from `1700` to `2017`.
- `PRIMARY_PROP_TYPE_EPA_CALC` — such as `Multifamily Housing`, `K-12 School` or `Office`.
- `OPA_SQUARE_FOOTAGE` — from `0` to `13000000`.
- `ELECTRICITY_USE_KBTU` — such as `#VALUE!`, `1076183.697` or `15205414.22`. Null on some rows.
- `NATURAL_GAS_USE_KBTU` — from `0` to `492693611`. Null on some rows.
- `FUEL_OIL_02_USE_KBTU` — from `0` to `15072774`. Null on most rows.
- `STEAM_USE_KBTU` — from `0` to `128000000000`. Null on most rows.
- `ENERGY_STAR_SCORE` — from `1` to `100`. Null on some rows.
- `SITE_EUI_KBTUFT2` — from `0` to `156978`. Null on some rows.
- `SOURCE_EUI_KBTUFT2` — from `0` to `439538`. Null on some rows.
- `WATER_USE_ALL_KGAL` — from `0` to `4738187`. Null on some rows.
- `TOTAL_GHG_EMISSIONS_MTCO2E` — from `0` to `8483927`. Null on some rows.
- `X_COORD` — from `-75.2704` to `-74.9593`.
- `Y_COORD` — from `39.8734` to `40.13`.
- `NOTES` — null on every row.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

Several columns are text, not numbers, because the source holds values such as `Not Available` or `#VALUE!`. Cast with `TRY_CAST` before you sum or average.

## Example queries

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2018/energy_benchmarking_reported_2018.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_reported_2018.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
