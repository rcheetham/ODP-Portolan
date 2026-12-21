# AGENTS.md — People Released to Philadelphia from Prison & Jail

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset includes people released to Philadelphia from the Philadelphia Department of Prisons (PDP) and the Pennsylvania Department of Correction (PA DOC). Releases from Federal (BOP) incarceration are not included.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pdp_state_releases/pdp_state_releases.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`pdp_state_releases.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is annually ([source](https://opendataphilly.org/datasets/people-released-to-philadelphia-from-prison-jail/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
