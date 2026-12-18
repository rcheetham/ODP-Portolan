# AGENTS.md — Licenses and Inspections Ease of Business

Guidance for AI agents and LLMs working with this collection.

## Overview

This table provides review times for L&I plan reviews. This does not reflect total permit review times, only L&I-specific review times.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_ease_of_business/li_ease_of_business.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_ease_of_business.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-ease-of-business/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
