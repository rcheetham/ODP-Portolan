# AGENTS.md — Civil Service Positions Details (Pay Ranges)

Guidance for AI agents and LLMs working with this collection.

## Overview

These datasets show job classification and pay ranges details about Civil Service positions approved by the Civil Service commission and Administrative board. This collection mirrors the `hr_pay_range` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hr_pay_range/hr_pay_range.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one civil service pay range. Each `step_*` column is the pay at that step. `pay_range` joins to `pay_range` in `hr_job_class`.

- `pay_range` — such as `EP19`, `EP20` or `EP21`.
- `step_1` — from `16.85` to `304042`. Null on some rows.
- `step_2` — from `17.25` to `325763`. Null on some rows.
- `step_3` — from `22.78` to `347480`. Null on some rows.
- `step_4` — from `23.39` to `369199`. Null on some rows.
- `step_5` — from `38053` to `390912`. Null on some rows.
- `step_6` — such as `62664`, `66856` or `69317`. Null on most rows.
- `step_7` — one of `64717`, `72609` or `76381`. Null on most rows.
- `step_8` — one of `66798`, `76059` or `77855`. Null on most rows.
- `hourly_rate` — from `63.46` to `227.87`. Null on most rows.
- `start_date` — from 2024 to 2026.
- `family` — such as `2`, `3` or `1`.
- `step_count` — such as `5`, `4` or `6`. `5` is most rows.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

## Versions

`hr_pay_range.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/civil-service-positions-details/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
