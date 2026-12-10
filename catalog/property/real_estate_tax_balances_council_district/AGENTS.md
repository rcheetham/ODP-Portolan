# AGENTS.md — Real Estate Tax Balances by Council District

Guidance for AI agents and LLMs working with this collection.

## Overview

Real estate accounts with tax balances, aggregated by council district. The totals include overdue balances in the current tax year and delinquencies from previous tax years. A table without geometry.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/real_estate_tax_balances_council_district/real_estate_tax_balances_council_district.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`real_estate_tax_balances_council_district.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/real-estate-tax-balances/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
