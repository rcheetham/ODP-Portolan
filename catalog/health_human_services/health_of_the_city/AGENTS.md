# AGENTS.md — Health of the City

Guidance for AI agents and LLMs working with this collection.

## Overview

The Health of the City report summarizes data on community health in Philadelphia through interactive charts and maps. The Health of the City table contains aggregate metrics on population statistics, social determinants of health, and health outcomes that were used to build this report.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/health_of_the_city/health_of_the_city.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`health_of_the_city.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/health-of-the-city/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
