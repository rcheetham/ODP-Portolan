# AGENTS.md — Philadelphia Vital Statistics - Natality (Births) (by planning district)

Guidance for AI agents and LLMs working with this collection.

## Overview

Vital Statistics tables that contain aggregate metrics on the natality (births) of Philadelphia residents. Included in these datasets are natality metrics by planning district or citywide. This collection mirrors the `Vital_Natality_PD` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/vital_natality_pd/vital_natality_pd.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one birth metric for one planning district, year and group.

- `geography_name` — the planning district.
- `year` — the year.
- `sex`, `age_category` — the group. `age_category` is `All ages` or `15-19`.
- `metric_name` — such as `count_births`, `percent_preterm_births` or `teen_births_crude_rate_per_1000`.
- `metric_value` — the value. `-99999` marks a suppressed value.
- `quality_flag` — empty, `suppressed` or `unreliable`.
- `estimate_type` — `Final` or `Preliminary`.

## Example queries

Births per year, citywide:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year, sum(metric_value) AS births
FROM read_parquet(getvariable('base') || '/health_human_services/vital_natality_pd/vital_natality_pd.parquet')
WHERE metric_name = 'count_births' AND metric_value <> -99999
GROUP BY 1 ORDER BY 1;
```

## Versions

`vital_natality_pd.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-vital-statistics-natality-births/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
