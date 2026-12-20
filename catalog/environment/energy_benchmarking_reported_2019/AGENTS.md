# AGENTS.md — Large Building Energy Benchmarking Data (reported 2019)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `Properties_Reported_2019` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_reported_2019/energy_benchmarking_reported_2019.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one property that reported its energy use to the City for that year under the building energy benchmarking law.

- `PORTFOLIO_MANAGER_ID` — unique on every row, such as `16288`.
- `STREET_ADDRESS` — such as `1001-41 WALNUT ST`, `3401-41 N BROAD ST` or `7999 STATE RD`.
- `PROPERTY_NAME` — such as `Auroras Encore LLC`, `Fox Chase` or `Lannett Company`.
- `PHILADELPHIA_BUILDING_ID` — such as `777509000`, `771020000` or `Multiple`.
- `POSTAL_CODE` — such as `19103`, `19104` or `19107`.
- `NUM_OF_BUILDINGS` — from `0` to `180`.
- `YEAR_BUILT` — from `1756` to `2019`.
- `PRIMARY_PROP_TYPE_EPA_CALC` — such as `Multifamily Housing`, `K-12 School` or `Office`.
- `TOTAL_FLOOR_AREA_BLD_PK_FT2` — from `20` to `13000000`.
- `ELECTRICITY_USE_KBTU` — from `359.284` to `977563249`. Null on some rows.
- `NATURAL_GAS_USE_KBTU` — from `0` to `685921129`. Null on some rows.
- `FUEL_OIL_02_USE_KBTU` — from `0` to `46777441`. Null on most rows.
- `STEAM_USE_KBTU` — from `0` to `14471179930`. Null on most rows.
- `ENERGY_STAR_SCORE` — from `1` to `100`. Null on some rows.
- `SITE_EUI_KBTUFT2` — from `0` to `140796`. Null on some rows.
- `SOURCE_EUI_KBTUFT2` — from `0` to `368757`. Null on some rows.
- `WATER_USE_ALL_KGAL` — from `0` to `2634888`. Null on some rows.
- `WATER_SCORE` — from `1` to `100`. Null on most rows.
- `TOTAL_GHG_EMISSIONS_MTCO2E` — from `0` to `961916`. Null on some rows.
- `NOTES` — `Possible Errors` on every row that has a value. Null on most rows.
- `X_COORD` — from `-75.2704` to `-74.9593`.
- `Y_COORD` — from `39.8734` to `40.13`.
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
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2019/energy_benchmarking_reported_2019.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_reported_2019.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
