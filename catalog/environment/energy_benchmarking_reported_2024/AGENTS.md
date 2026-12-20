# AGENTS.md — Large Building Energy Benchmarking Data (reported 2024)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `properties_reported_2024` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_reported_2024/energy_benchmarking_reported_2024.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one property that reported its energy use to the City for that year under the building energy benchmarking law.

- `x` — from `2662259` to `2749137`.
- `y` — from `208379` to `303263`.
- `y_lat` — such as `39.95069107`, `40.00474106` or `40.06024572`.
- `x_lon` — such as `-75.17102733`, `-74.98575208` or `-75.15221053`.
- `id` — unique on every row, such as `95456`.
- `portfolio_manager_id` — from `16288` to `88107924`. Null on some rows.
- `property_name` — such as `PHILADELPHIA, PA`, `27139-Philadelphia / Academy & Grant` or `380 - University Village-Temple`. Null on some rows.
- `street_address` — such as `130 S 18TH ST`, `9801 Frankford Avenue` or `3401-41 N. Broad Street`.
- `postal_code` — such as `19103`, `19104` or `19107`. Null on some rows.
- `num_of_buildings` — from `0` to `180`. Null on some rows.
- `year_built` — from `1111` to `2025`. Null on some rows.
- `primary_prop_type_epa_calc` — such as `Multifamily Housing`, `K-12 School` or `Office`. Null on some rows.
- `total_floor_area_bld_pk_ft2` — such as `60000`, `110000` or `65000`. Null on some rows.
- `electric_use_kbtu` — from `0` to `1045923441`. Null on some rows.
- `natural_gas_use_kbtu` — from `0` to `808579907`. Null on some rows.
- `fuel_oil_02_use_kbtu` — from `81972` to `14292054`. Null on most rows.
- `steam_use_kbtu` — from `0` to `1889978798`. Null on most rows.
- `energy_star_score` — from `1` to `100`. Null on some rows.
- `site_eui_kbtuft2` — from `0.2` to `13080`. Null on some rows.
- `source_eui_kbtuft2` — from `0.6` to `15751.2`. Null on some rows.
- `weather_norm_site_eui_kbtuft2` — from `0.2` to `15372.2`. Null on some rows.
- `weather_norm_source_eui_kbtuf` — from `0.6` to `18509`. Null on some rows.
- `total_ghg_emissions_mtco2e` — from `0` to `197016`. Null on some rows.
- `water_use_all_kgal` — from `0` to `8159688`. Null on some rows.
- `water_score` — from `1` to `100`. Null on most rows.
- `estar_certified` — such as `No`, `01/16/2013` or `01/19/2024`. `No` is most rows. Null on some rows.
- `compliance_type` — one of `Required Compliance` or `Voluntary Compliance`. `Required Compliance` is most rows.
- `benchmarking_status` — one of `Complied` or `Voluntarily Complied`. `Complied` is most rows. Null on some rows.
- `philadelphia_building_id` — such as `777014000`, `771020000` or `777570000`. Null on some rows.
- `data_year` — `2024` on every row.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

Several columns are text, not numbers, because the source holds values such as `Not Available` or `#VALUE!`. Cast with `TRY_CAST` before you sum or average.

## Example queries

Rows per `compliance_type`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "compliance_type", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2024/energy_benchmarking_reported_2024.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2024/energy_benchmarking_reported_2024.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_reported_2024.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
