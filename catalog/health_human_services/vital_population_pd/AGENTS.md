# AGENTS.md — Philadelphia Vital Statistics - Population Metrics (by planning district)

Guidance for AI agents and LLMs working with this collection.

## Overview

Population metrics are provided at the census tract, planning district, and citywide levels of geography. You can find related vital statistics tables that contain aggregate metrics on natality (births) and mortality (deaths) of Philadelphia residents as well as social determinants of health metrics at the city and planning district levels of geography. This collection mirrors the `Vital_Population_PD` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_population_pd/vital_population_pd.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one planning district in one census year.

- `geography_name` — the planning district. Every value matches `dist_name` in `planning_districts`.
- `year` — `2010` or `2020`.
- `count_*`, `percent_*` — the population and the groups, as in `vital_population_ct`.

## Example queries

Population change by planning district:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT geography_name,
       max(count_all_races_ethnicities) FILTER (WHERE year = 2010) AS pop_2010,
       max(count_all_races_ethnicities) FILTER (WHERE year = 2020) AS pop_2020
FROM read_parquet(getvariable('base') || '/health_human_services/vital_population_pd/vital_population_pd.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`vital_population_pd.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-vital-statistics-population-metrics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
