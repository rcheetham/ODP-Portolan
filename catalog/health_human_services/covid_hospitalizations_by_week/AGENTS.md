# AGENTS.md — COVID Hospitalizations

Guidance for AI agents and LLMs working with this collection.

## Overview

The City's COVID datasets are a snapshot in time from 2020 to December 2024. This table breaks down the hospitalizations within the city limits by census categories.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/covid_hospitalizations_by_week/covid_hospitalizations_by_week.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`covid_hospitalizations_by_week.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/covid-hospitalizations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
