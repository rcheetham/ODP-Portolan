# AGENTS.md — Community Services

Guidance for AI agents and LLMs working with this collection.

## Overview

A list of humanitarian resources within Philadelphia. Includes homeless shelters, health clinics, food pantries, soup kitchens, women and children shelters, etc.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/community_services/community_services.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`community_services.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-services/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
