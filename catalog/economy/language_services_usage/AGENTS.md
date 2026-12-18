# AGENTS.md — Language Services Usage

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset tracks usage of the City's language access services through contracts with external vendors for translation and interpretation.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/language_services_usage/language_services_usage.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`language_services_usage.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/language-services-usage/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
