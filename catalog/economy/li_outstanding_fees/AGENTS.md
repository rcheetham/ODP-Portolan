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

## Schema & field notes

One row is one L&I case with unpaid fees. The table has no geometry.

- `casenumber` — the case. It is unique. Most are in the form `CF-2025-012345`. Older cases are numbers only.
- `jobid` — the job. It is unique.
- `addressobjectid` — the City address key. Null on some rows. About a third of the addresses also occur in `addressobjectid` of `li_business_licenses`.
- `outstandingfees` — the unpaid amount in dollars.
- `feetypes` — such as `Violation Fine` or `Re-Investigation Fee`. `Hansen Converted` marks fees moved from the older Hansen system.
- `feeissueddate` — when the fee was issued.

## Example queries

Unpaid dollars by fee type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT feetypes, count(*) AS cases, sum(outstandingfees) AS dollars
FROM read_parquet(getvariable('base') || '/economy/li_outstanding_fees/li_outstanding_fees.parquet')
GROUP BY 1 ORDER BY 3 DESC;
```

## Versions

`li_outstanding_fees.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-outstanding-fees-fines/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
