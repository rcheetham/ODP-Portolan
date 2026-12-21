# AGENTS.md — Residency Waivers

Guidance for AI agents and LLMs working with this collection.

## Overview

The table below shows which job positions have received a waiver from the following residency requirements. To get a job with the City, you must fulfill certain residency requirements: -Exempt positions: You must move to Philadelphia within six months after your appointment date.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/hr_residency_waiver/hr_residency_waiver.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`hr_residency_waiver.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/residency-waivers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
