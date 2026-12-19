# AGENTS.md — Campaign Finance: Unpaid debts

Guidance for AI agents and LLMs working with this collection.

## Overview

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the unpaid debts table.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/campfin_unpaid_debts/campfin_unpaid_debts.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The table has most columns of `campfin_expenditures`, with `creditor_*` columns in place of `payee_*`. The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `transaction_type` — `Unpaid Debts` on every row. `transaction_amount` — the debt.
- `transaction_date` — as the filer reported it. The dates run from 1989 to 2029, so some are wrong.
- `filer_name`, `filer_id` — who owes. A few filers hold many of the rows.
- `creditor_name` and the other `creditor_*` columns — who is owed. Many are null on every row.
- `report_doc_type` — `CFR - Schedule IV` on most rows.

## Data quality & usage notes

A debt appears again in each report that lists it. The rows hold fewer than half as many distinct debts, by filer, creditor, amount and date. Do not add the amounts across reports. Use the latest report of each filer, or `ending_unpaid_debts` in `campfin_summary`.

## Example queries

Debts listed in each filer's latest report:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

WITH d AS (
  SELECT * FROM read_parquet(getvariable('base') || '/elections_politics/campfin_unpaid_debts/campfin_unpaid_debts.parquet')
)
SELECT filer_name, round(sum(transaction_amount)) AS unpaid
FROM d
WHERE report_id = (SELECT max(report_id) FROM d AS l WHERE l.filer_id = d.filer_id)
GROUP BY 1 ORDER BY 2 DESC
LIMIT 20;
```

## Versions

`campfin_unpaid_debts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/campaign-finance-reports/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
