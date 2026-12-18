# AGENTS.md — Narcan Administrations By ZIP Code

Guidance for AI agents and LLMs working with this collection.

## Overview

Percent change of Narcan administrations in each zip code by year.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/narcan_administrations_zip/narcan_administrations_zip.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`narcan_administrations_zip.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/narcan-administrations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
