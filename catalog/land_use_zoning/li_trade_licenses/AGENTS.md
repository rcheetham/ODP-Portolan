# AGENTS.md — Licenses and Inspections Trade Licenses

Guidance for AI agents and LLMs working with this collection.

## Overview

Information regarding individuals who have applied for trades licenses such as General Contractor, Master Plumber, and more. Information includes the individual's name, license number, license status, issue date, expiration date, company name, and revenue code.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_trade_licenses/li_trade_licenses.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`li_trade_licenses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-trade-licenses/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
