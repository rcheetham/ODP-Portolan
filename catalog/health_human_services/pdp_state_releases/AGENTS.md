# AGENTS.md — People Released to Philadelphia from Prison & Jail

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset includes people released to Philadelphia from the Philadelphia Department of Prisons (PDP) and the Pennsylvania Department of Correction (PA DOC). Releases from Federal (BOP) incarceration are not included.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pdp_state_releases/pdp_state_releases.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one person released to Philadelphia from the Philadelphia Department of Prisons or the Pennsylvania Department of Corrections. `custody_agency` says which.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `custody_agency` — one of `PDP` or `State`. `PDP` is most rows.
- `date_of_release` — from 2014 to 2015.
- `sex` — such as `Male` or `Female`. `Male` is most rows.
- `age` — from `15` to `83`.
- `race_ethnicity` — such as `Black`, `Hispanic` or `White`. `Black` is most rows.
- `zip` — from `8052` to `85381`. Null on some rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

`zip` is an integer, so ZIP codes that start with `0` lost the zero.

## Example queries

Rows per `race_ethnicity`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "race_ethnicity", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pdp_state_releases/pdp_state_releases.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`pdp_state_releases.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is annually ([source](https://opendataphilly.org/datasets/people-released-to-philadelphia-from-prison-jail/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
