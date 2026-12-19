# AGENTS.md — Air Quality Index Days

Guidance for AI agents and LLMs working with this collection.

## Overview

Number of bad AQI (air quality index) days, dating back to 1990.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/air_quality_index_days/air_quality_index_days.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`air_quality_index_days.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is annually ([source](https://opendataphilly.org/datasets/air-quality-index-days/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
