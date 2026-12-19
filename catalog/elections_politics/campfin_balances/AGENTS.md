# AGENTS.md — Campaign Finance: Balances

Guidance for AI agents and LLMs working with this collection.

## Overview

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the balances table.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/campfin_balances/campfin_balances.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `report_id` — the report. Each row is one report, and `report_id` is unique on every row.
- `filer_id`, `filer_name` — the filer.
- `report_year`, `report_cycle_name`, `election_date` — the cycle of the report.
- `beginning_cash_balance`, `ending_cash_balance` — the cash at the start and end of the cycle. Both can be negative.
- `sum_itmz_monetary_contribution`, `sum_itmz_inkind_contribution`, `utmz_monetary_contribution`, `utmz_in_kind_contribution`, `total_monetary_contribution` — the contributions in the cycle, itemized and not itemized.
- `num_contributions`, `num_expenditures` — the counts in the report. `num_paper_filings` — the paper filings of the filer.
- `unpaid_debts` — the debts that the filer reported. It is `0` on nearly every row.
- `the_geom`, `the_geom_webmercator` — empty text columns from the Carto table.

## Data quality & usage notes

The values are as the filers reported them. Some filers report a negative cash balance.

## Example queries

The latest ending balance of each filer:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT filer_id, arg_max(filer_name, report_id) AS filer,
       arg_max(ending_cash_balance, report_id) AS ending_cash
FROM read_parquet(getvariable('base') || '/elections_politics/campfin_balances/campfin_balances.parquet')
GROUP BY 1 ORDER BY 3 DESC
LIMIT 20;
```

## Versions

`campfin_balances.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/campaign-finance-reports/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
