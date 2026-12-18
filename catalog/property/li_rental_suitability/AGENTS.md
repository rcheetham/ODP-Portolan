# AGENTS.md — Certified for Rental Suitability

Guidance for AI agents and LLMs working with this collection.

## Overview

Properties that have applied and been approved as suitable for renting.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/li_rental_suitability/li_rental_suitability.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_rental_suitability.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/certified-for-rental-suitability/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
