# AGENTS.md — Real Estate Tax Balances by Census Tract

Guidance for AI agents and LLMs working with this collection.

## Overview

Real estate accounts with tax balances, aggregated by census tract. The totals include overdue balances in the current tax year and delinquencies from previous tax years. A table without geometry.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/real_estate_tax_balances_census_tract/real_estate_tax_balances_census_tract.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

- `census_tract` — the 11-digit tract GEOID, or `Other/Unidentified`.
- `num_props` — the number of accounts with a balance.
- `min_period`, `max_period` — the earliest and latest tax years with a balance.
- `principal`, `interest`, `penalty`, `other` — the parts of the balance, in dollars. `balance` is their sum.
- `avg_balance` — `balance` divided by `num_props`.

## Data quality & usage notes

Each table has an `Other/Unidentified` row for accounts the publisher could not place. Exclude it before a join.

The totals include overdue balances in the current tax year and delinquencies from previous years.

Most tract GEOIDs match `census_tracts_2010.GEOID10`. The rest are 2020 tracts, which this catalog does not hold yet.

## Example queries

Balances whose tract matches a 2010 tract, against those that do not:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT t.GEOID10 IS NOT NULL AS matches_2010, count(*) AS tracts, round(sum(b.balance)) AS balance
FROM read_parquet(getvariable('base') || '/property/real_estate_tax_balances_census_tract/real_estate_tax_balances_census_tract.parquet') b
LEFT JOIN read_parquet(getvariable('base') || '/boundaries/census_tracts_2010/census_tracts_2010.parquet') t ON t.GEOID10 = b.census_tract
GROUP BY 1;
```

## Versions

`real_estate_tax_balances_census_tract.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/real-estate-tax-balances/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
