# AGENTS.md — Community Health Assessment 2017: Citywide Over Time

Guidance for AI agents and LLMs working with this collection.

## Overview

The 2017 Community Health Assessment datasets are a snapshot in time and have since been restructured and released as the Health of the City Report. For current data, please use the The Health of the City data.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/cha_2017_citywide_over_time/cha_2017_citywide_over_time.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`cha_2017_citywide_over_time.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-health-assessment-philadelphia-department-of-public-health/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
