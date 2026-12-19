# AGENTS.md — Campaign Finance: Summary of each filer

Guidance for AI agents and LLMs working with this collection.

## Overview

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the summary of each filer table.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/campfin_summary/campfin_summary.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `filer_id`, `filer_name`, `report_year` — each row is one filer in one report year. A few filer and year pairs appear twice.
- `filer_type` and the `filer_*` and `candidate_*` columns — as in `campfin_expenditures`. `candidate_incumbency` is set on a few rows, although the City metadata catalog says it is not populated.
- `first_report_id`, `first_report_date`, `last_report_id`, `last_report_date` — the first and last reports of the filer in the year.
- `beginning_cash_balance`, `ending_cash_balance`, `ending_unpaid_debts` — the balances for the year.
- `total_contributions`, `total_monetary_contribution`, `total_in_kind_donations`, `total_expenditures` and the `sum_*` columns — the totals for the year.
- `num_contributions`, `num_expenditures`, `num_digital_filings`, `num_paper_filings` — the counts for the year.
- `is_terminated_year` — whether the filer ended the committee that year. It is null on some rows.
- `the_geom`, `the_geom_webmercator` — empty text columns from the Carto table.

## Data quality & usage notes

This is the table to use for totals per filer and year. The transaction tables repeat amended reports and listed debts.

## Example queries

Contributions and spending per filer type and year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT report_year, filer_type,
       round(sum(total_contributions)) AS contributions,
       round(sum(total_expenditures)) AS expenditures
FROM read_parquet(getvariable('base') || '/elections_politics/campfin_summary/campfin_summary.parquet')
GROUP BY 1, 2 ORDER BY 1 DESC, 3 DESC;
```

## Versions

`campfin_summary.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/campaign-finance-reports/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
