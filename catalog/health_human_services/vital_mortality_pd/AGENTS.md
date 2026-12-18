# AGENTS.md — Philadelphia Vital Statistics - Mortality (Deaths) (by planning district)

Guidance for AI agents and LLMs working with this collection.

## Overview

Vital Statistics tables that contain aggregate metrics on the mortality (deaths) of Philadelphia residents. Included in these datasets are mortality metrics by planning district or citywide. This collection mirrors the `Vital_Mortality_PD` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_mortality_pd/vital_mortality_pd.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one metric for one planning district, year and group. The table is long: one row holds one value.

- `geography_name` — the planning district. Each polygon repeats on many rows.
- `year` — the year. Null on every row of the infant and perinatal metrics.
- `sex`, `race_ethnicity`, `age_category` — the group. `race_ethnicity` is `All races/ethnicities` on every row.
- `leading_cause_death` — the cause, or `All causes`.
- `metric_name` — such as `count_of_deaths`, `age_adjusted_mortality_rate_per_100k` or `life_expectancy_at_birth`.
- `metric_value` — the value. `-99999` marks a suppressed value, and every such row has `quality_flag = 'suppressed'`.
- `quality_flag` — empty, `suppressed` or `unreliable`.
- `estimate_type` — `Final` or `Preliminary`.

## Data quality & usage notes

- Filter on one `metric_name` and one group before you aggregate.
- Exclude `metric_value = -99999` before you average or sum.

## Example queries

Female life expectancy by planning district in the latest year. The table gives life expectancy by sex only:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT geography_name, year, metric_value AS life_expectancy, estimate_type
FROM read_parquet(getvariable('base') || '/health_human_services/vital_mortality_pd/vital_mortality_pd.parquet')
WHERE metric_name = 'life_expectancy_at_birth' AND sex = 'Female' AND metric_value <> -99999
QUALIFY year = max(year) OVER ()
ORDER BY metric_value;
```

## Versions

`vital_mortality_pd.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-vital-statistics-mortality-deaths/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
