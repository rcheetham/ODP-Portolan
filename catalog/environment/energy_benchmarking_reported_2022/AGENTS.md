# AGENTS.md — Large Building Energy Benchmarking Data (reported 2022)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `Properties_Reported_2022` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_reported_2022/energy_benchmarking_reported_2022.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one property that reported its energy use to the City for that year under the building energy benchmarking law.

- `portfolio_manager_id` — unique on every row, such as `0`.
- `philadelphia_building_id` — such as `777509000` or `771020000`.
- `street_address` — such as `1001-41 WALNUT ST`, `3401-41 N BROAD ST` or `7999 STATE RD`.
- `property_name` — such as `Auroras Encore LLC`, `PHILADELPHIA, PA` or `Fox Chase`.
- `postal_code` — such as `19104`, `19103` or `19107`.
- `num_of_buildings` — from `0` to `180`.
- `year_built` — from `0` to `2023`.
- `primary_prop_type_epa_calc` — such as `Multifamily Housing`, `K-12 School` or `Office`.
- `total_floor_area_bld_pk_ft2` — from `0` to `13000000`.
- `electric_use_kbtu` — from `0` to `974127024`.
- `natural_gas_use_kbtu` — from `0` to `572347911`.
- `fuel_oil_02_use_kbtu` — from `0` to `17815813`.
- `steam_use_kbtu` — from `0` to `1610361855`.
- `energy_star_score` — from `0` to `100`.
- `site_eui_kbtuft2` — from `0` to `437.2`.
- `source_eui_kbtuft2` — from `0` to `1052.4`.
- `weather_norm_site_eui_kbtuft2` — from `0` to `429.6`.
- `weather_norm_sour_eui_kbtuft2` — from `0` to `1052.4`.
- `total_ghg_emissions_mtco2e` — from `0` to `192861`.
- `water_use_all_kgal` — from `0` to `730268`.
- `district_chilled_water` — from `0` to `78449352`.
- `estar_certified` — such as `No` or `Yes`. `No` is most rows.
- `compliance_type` — such as `Required Compliance` or `Voluntary Compliance`. `Required Compliance` is most rows.
- `benchmarking_status` — such as `Complied` or `Voluntarily Complied`. `Complied` is most rows.
- `x_coord` — from `-75.2742` to `0`.
- `y_coord` — from `-75.2231` to `40.1332`.
- `data_year`, `water_score` — each holds one value on every row, so they carry no information.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.
Some rows have no geometry.

Several columns are text, not numbers, because the source holds values such as `Not Available` or `#VALUE!`. Cast with `TRY_CAST` before you sum or average.

## Example queries

Rows per `estar_certified`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "estar_certified", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2022/energy_benchmarking_reported_2022.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2022/energy_benchmarking_reported_2022.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_reported_2022.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
