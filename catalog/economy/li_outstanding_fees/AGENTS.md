# AGENTS.md — Licenses and Inspections: Outstanding Fees and Fines

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset shows combined outstanding fee and fine totals for cases where an investigation has been completed and a balance is due. Records from this table can be joined to cases on jobid for more case details, including location.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_outstanding_fees/li_outstanding_fees.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_outstanding_fees.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-outstanding-fees-fines/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
