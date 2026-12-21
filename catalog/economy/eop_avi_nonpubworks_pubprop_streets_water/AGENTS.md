# AGENTS.md — Economic Opportunity Plans (Aviation, Public Property, Streets and Water)

Guidance for AI agents and LLMs working with this collection.

## Overview

Economic Opportunity Plans (EOP) of City contracts and projects. The OpenDataPhilly record gives no other description. This collection mirrors the `eop_avi_nonpubworks_pubprop_streets_water` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/eop_avi_nonpubworks_pubprop_streets_water/eop_avi_nonpubworks_pubprop_streets_water.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`eop_avi_nonpubworks_pubprop_streets_water.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/economic-opportunity-plans/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
