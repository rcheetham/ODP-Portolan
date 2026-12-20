# AGENTS.md — Large Building Energy Benchmarking Data (reported 2023)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains annual building and performance data for those properties required to report. Property data is pulled from the Office of Property Assessment. This collection mirrors the `properties_reported_2023` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/energy_benchmarking_reported_2023/energy_benchmarking_reported_2023.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one property that reported its energy use to the City for that year under the building energy benchmarking law.

- `y_lat` — such as `39.95175702`, `40.06077865` or `39.99323891`. Null on some rows.
- `x_lon` — such as `-75.15407937`, `-75.20993675` or `-74.98575071`. Null on some rows.
- `id` — from `95457` to `246758`. Null on some rows.
- `portfolio_manager_id` — from `0` to `64889592`. Null on some rows.
- `property_name` — such as `9901 Blue Grass`, `BHB Group Investments LLC` or `Belmont`. Null on some rows.
- `street_address` — such as `500 West Willow Grove Ave.`, `2100 North 49th Street` or `801 MARKET ST`.
- `postal_code` — from `0` to `191063908`. Null on some rows.
- `num_of_buildings` — such as `1`, `2` or `3`. `1` is most rows. Null on most rows.
- `year_built` — from `0` to `2023`. Null on some rows.
- `primary_prop_type_epa_calc` — such as `Multifamily Housing`, `K-12 School` or `Office`. Null on some rows.
- `total_floor_area_bld_pk_ft2` — from `0` to `10236120`. Null on some rows.
- `electric_use_kbtu` — from `0` to `962968512`. Null on some rows.
- `natural_gas_use_kbtu` — from `0` to `613914752`. Null on some rows.
- `fuel_oil_02_use_kbtu` — such as `0`, `276000` or `104397`. Null on most rows.
- `steam_use_kbtu` — from `0` to `1570841984`. Null on most rows.
- `energy_star_score` — from `0` to `100`. Null on some rows.
- `site_eui_kbtuft2` — from `0` to `10873.3`. Null on some rows.
- `source_eui_kbtuft2` — from `0` to `13096.9`. Null on some rows.
- `weather_norm_site_eui_kbtuft2` — from `0` to `13922.4`. Null on some rows.
- `weather_norm_source_eui_kbtuf` — from `0` to `16765.7`. Null on some rows.
- `total_ghg_emissions_mtco2e` — from `0` to `190512`. Null on some rows.
- `water_use_all_kgal` — from `0` to `658462`. Null on some rows.
- `water_score` — from `0` to `100`. Null on most rows.
- `estar_certified` — such as `no`, `No` or `yes`. `no` is most rows.
- `compliance_type` — one of `Required Compliance` or `Voluntary Compliance`. `Required Compliance` is most rows.
- `benchmarking_status` — one of `Complied` or `Voluntarily Complied`. `Complied` is most rows.
- `point_x` — from `2662258` to `2748561`. Null on some rows.
- `point_y` — from `207789` to `303263`. Null on some rows.
- `philadelphia_building_id` — such as `771688000`, `772239900` or `775165500`. Null on some rows.
- `data_year` — `2023` on every row.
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
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2023/energy_benchmarking_reported_2023.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/energy_benchmarking_reported_2023/energy_benchmarking_reported_2023.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`energy_benchmarking_reported_2023.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/large-building-energy-benchmarking-data/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
