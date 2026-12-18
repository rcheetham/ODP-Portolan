# AGENTS.md — Metrics for Philly Stat 360

Guidance for AI agents and LLMs working with this collection.

## Overview

Aggregated data used to populate cards and charts on the Philly Stat 360 dashbaord.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/phillystat360_metrics/phillystat360_metrics.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one value of one PhillyStat 360 metric for one period. The table has no geometry.

- `metricid` — the metric. It repeats once for each period and breakdown.
- `parentmetricid` — the parent metric of a breakdown. Some parents are not in the table.
- `metric` — the metric name.
- `period` — free text, such as `FY2027 - Q1`, `October 2026` or an AMI band.
- `periodstartdate` — the start of the period. Null on some rows.
- `value`, `target` — the measured value and the goal.
- `unit` — such as `count`, `Count`, `units` or `Percent`. Case varies.
- `unitlabel` — a label, or a number on some rows.
- `targettype` — `above` or `below`, with capitalized variants.
- `targetmet` — mostly 0 or 1, with some larger values.
- `comments` — notes, such as the AMI band of a housing metric.

## Data quality & usage notes

- Compare `unit` and `targettype` in lower case.
- `period` is not a date. Use `periodstartdate` to order rows in time.
- Treat `targetmet` values other than 0 and 1 with caution.

## Example queries

The newest value of each metric:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT metricid, metric, period, value, target, unit
FROM read_parquet(getvariable('base') || '/economy/phillystat360_metrics/phillystat360_metrics.parquet')
WHERE periodstartdate IS NOT NULL
QUALIFY row_number() OVER (PARTITION BY metricid ORDER BY periodstartdate DESC) = 1
LIMIT 10;
```

## Versions

`phillystat360_metrics.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/phillystat360-metrics/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
