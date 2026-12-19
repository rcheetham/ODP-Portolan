# AGENTS.md — L&I Board Decisions

Guidance for AI agents and LLMs working with this collection.

## Overview

The Department of Licenses and Inspections accepts appeals of violations, refusals, revocations and denials to the Board of Building Standards, the L&I Review Board and the Zoning Board of Adjustment. This collection holds the decisions of the appeal boards (LIRB, ZBA, BBS).

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_board_decisions/li_board_decisions.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_board_decisions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-appeals-of-code-violations-and-permit-refusals/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
