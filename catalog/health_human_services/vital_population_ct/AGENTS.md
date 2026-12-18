# AGENTS.md — Philadelphia Vital Statistics - Population Metrics (by census tract)

Guidance for AI agents and LLMs working with this collection.

## Overview

Population metrics are provided at the census tract, planning district, and citywide levels of geography. You can find related vital statistics tables that contain aggregate metrics on natality (births) and mortality (deaths) of Philadelphia residents as well as social determinants of health metrics at the city and planning district levels of geography. This collection mirrors the `Vital_Population_CT` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_ct/vital_population_ct.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one census tract in one census year.

- `geography_name` — the tract GEOID. The 2010 rows all match `geoid10` in `census_tracts_2010`. Most 2020 rows match too, because many tracts kept their GEOID.
- `year` — `2010` or `2020`.
- `count_all_races_ethnicities` — the population. `count_asian_pi_nh`, `count_black_nh`, `count_hispanic`, `count_multiracial_nh`, `count_white_nh` — the population of each group. `nh` means non-Hispanic.
- `percent_*` — the same groups as a share of the tract. Null for tracts with no population.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year, sum(count_all_races_ethnicities) AS population
FROM read_parquet(getvariable('base') || '/health_human_services/vital_population_ct/vital_population_ct.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`vital_population_ct.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-vital-statistics-population-metrics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
