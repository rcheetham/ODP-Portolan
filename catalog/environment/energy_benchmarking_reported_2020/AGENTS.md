# AGENTS.md — Large Building Energy Benchmarking Data (reported 2020)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `Properties_Reported_2020` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_reported_2020/energy_benchmarking_reported_2020.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one property that reported its energy use to the City for that year under the building energy benchmarking law.

- `PORTFOLIO_MANAGER_ID` — from `16288` to `18968756`.
- `STREET_ADDRESS` — such as `3401-41 N. Broad Street`, `1027 Filbert Street` or `1301 C.B. MOORE`.
- `PROPERTY_NAME` — such as `Auroras Encore LLC`, `Finishing Trades Institute` or `Link University City`.
- `PHILADELPHIA_BUILDING_ID` — such as `777509000`, `771020000` or `777014000`. Null on some rows.
- `POSTAL_CODE` — such as `19103`, `19104` or `19107`.
- `NUM_OF_BUILDINGS` — from `1` to `180`. Null on some rows.
- `YEAR_BUILT` — from `1700` to `2021`.
- `PRIMARY_PROP_TYPE_EPA_CALC` — such as `Multifamily Housing`, `K-12 School` or `Office`. Null on some rows.
- `TOTAL_FLOOR_AREA_BLD_PK_FT2` — from `112` to `14350000`. Null on some rows.
- `ELECTRICITY_USE_KBTU` — from `1041.8` to `3759392780`. Null on some rows.
- `NATURAL_GAS_USE_KBTU` — from `20` to `647566014`. Null on some rows.
- `FUEL_OIL_02_USE_KBTU` — from `2056.2` to `296431750`. Null on most rows.
- `STEAM_USE_KBTU` — from `728.3` to `19685209362`. Null on most rows.
- `ENERGY_STAR_SCORE` — from `1` to `100`. Null on some rows.
- `SITE_EUI_KBTUFT2` — from `0.1` to `107896`. Null on some rows.
- `SOURCE_EUI_KBTUFT2` — from `0` to `302109`. Null on some rows.
- `WATER_USE_ALL_KGAL` — from `0.2` to `2877729`. Null on some rows.
- `WATER_SCORE` — from `1` to `100`. Null on most rows.
- `TOTAL_GHG_EMISSIONS_MTCO2E` — from `0` to `1313508`. Null on some rows.
- `NOTES` — one of `Missing Water` or `Possible Error`. `Missing Water` is most rows. Null on most rows.
- `X_COORD` — from `-75.2704` to `-74.9593`.
- `Y_COORD` — from `39.8734` to `40.13`.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

Several columns are text, not numbers, because the source holds values such as `Not Available` or `#VALUE!`. Cast with `TRY_CAST` before you sum or average.

## Example queries

Rows per `NOTES`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "NOTES", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2020/energy_benchmarking_reported_2020.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2020/energy_benchmarking_reported_2020.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_reported_2020.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
