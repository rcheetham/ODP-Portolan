# AGENTS.md — OEO Registry of Certified Minority/Women/Disable Owned Business Enterprises

Guidance for AI agents and LLMs working with this collection.

## Overview

A database of all Minority/Women/Disable Owned (MWD) owned businesses that are registered with the City of Philadelphia's Office of Economic Opportunity (OEO).

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/oeo_registry/oeo_registry.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`oeo_registry.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/oeo-registry-of-certified-minoritywomendisable-owned-business-enterprises/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
