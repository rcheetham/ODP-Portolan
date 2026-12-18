# AGENTS.md — L&I Enforcement Actions

Guidance for AI agents and LLMs working with this collection.

## Overview

An enforcement action is L&I’s legally authorized intervention to stop unsafe or unlawful activity, require corrective action, and ensure compliance with city codes through notices, orders, fines, or operational restrictions. This datasets represents enforcement actions of the types listed in the metadata related to L&I cases where an investigation has been completed.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_enforcement_actions/li_enforcement_actions.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_enforcement_actions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-enforcement-actions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
