# AGENTS.md — Real Estate Tax Balances by ZIP Code

Guidance for AI agents and LLMs working with this collection.

## Overview

Real estate accounts with tax balances, aggregated by ZIP code. The totals include overdue balances in the current tax year and delinquencies from previous tax years. A table without geometry.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/real_estate_tax_balances_zip_code/real_estate_tax_balances_zip_code.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `zip_code` — the 5-digit ZIP code as a string, or `Other/Unidentified`.
- `num_props` — the number of accounts with a balance.
- `min_period`, `max_period` — the earliest and latest tax years with a balance.
- `principal`, `interest`, `penalty`, `other` — the parts of the balance, in dollars. `balance` is their sum.
- `avg_balance` — `balance` divided by `num_props`.

## Data quality & usage notes

Each table has an `Other/Unidentified` row for accounts the publisher could not place. Exclude it before a join.

The totals include overdue balances in the current tax year and delinquencies from previous years.

## Example queries

The ZIP codes with the largest balances:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT zip_code, num_props, balance
FROM read_parquet(getvariable('base') || '/property/real_estate_tax_balances_zip_code/real_estate_tax_balances_zip_code.parquet')
WHERE zip_code <> 'Other/Unidentified'
ORDER BY balance DESC LIMIT 10;
```

## Versions

`real_estate_tax_balances_zip_code.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/real-estate-tax-balances/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
