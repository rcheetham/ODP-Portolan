# AGENTS.md — Philadelphia Vital Statistics - Social Determinants of Health (SDOH) (by planning district)

Guidance for AI agents and LLMs working with this collection.

## Overview

Social determinants of health metrics at the city and planning district levels of geography. Please refer to the metadata links below for variable definitions and this technical notes document to access detailed technical notes and variable definitions. This collection mirrors the `Vital_Social_Determinants_PD` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_social_determinants_pd/vital_social_determinants_pd.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one metric for one planning district and year.

- `geography_name` — the planning district.
- `metric_name` — such as `percent_of_population_in_poverty` or `percent_of_population_without_health_insurance`.
- `metric_value` — the value.
- `year` — the year of the estimate.
- `source` — `American Community Survey 5-Year Estimates`, `Decennial Census` or `Behavioral Risk Factor Surveillance System PLACES Small Area Estimates`.

## Data quality & usage notes

The years differ by metric and source. Check the years of a metric before you compare districts.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT metric_name, source, list(DISTINCT year ORDER BY year) AS years
FROM read_parquet(getvariable('base') || '/health_human_services/vital_social_determinants_pd/vital_social_determinants_pd.parquet')
GROUP BY 1, 2 ORDER BY 1;
```

## Versions

`vital_social_determinants_pd.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-vital-statistics-social-determinants-of-health-sdoh/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
