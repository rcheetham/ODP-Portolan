# AGENTS.md — Campaign Finance: All transactions

Guidance for AI agents and LLMs working with this collection.

## Overview

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the all transactions table.

## Accessing the data

The rows are split into one Parquet file per year of `transaction_date`, at
`year=<YYYY>/campfin_transactions.parquet`. Read one year over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/campfin_transactions/year=2025/campfin_transactions.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/elections_politics/campfin_transactions/year=*/campfin_transactions.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `transaction_date`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

## Schema & field notes

The table holds every transaction type in one table: contributions, expenditures, other receipts and unpaid debts. The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/). Several columns are "Not currently populated", and they are null on every row.

- `transaction_id` — the transaction. It is unique in each year file.
- `transaction_type` — such as `Monetary Contributions`, `Expenditures`, `Other Receipts` or `Unpaid Debts`. Monetary contributions are most rows.
- `transaction_date` — as the filer reported it. It sets the year file.
- `transaction_amount`, `transaction_description` — the amount and the filer's text.
- `entity_name`, `entity_type` and the other `entity_*` columns — the other party: the donor of a contribution or the payee of an expenditure. `entity_type` is `Not Specified` on most rows.
- `filer_*`, `candidate_*`, `report_*`, `election_type` — as in `campfin_expenditures`.

## Data quality & usage notes

The reports start in 2019. The `year=2018` file holds every transaction dated 2018 or earlier, back to 1989. They are a few unpaid debts, with dates as the filers reported them. One debt has a `transaction_date` in 2029. It is in the no-date file, with its date unchanged. The owner of the data was asked to confirm the date is a typo. Filter on `transaction_date` to separate the years.

Each contribution in `campfin_contributions` is also a row here, and so is each expenditure in `campfin_expenditures`. Use one table, not both. A debt repeats in each report that lists it, as in `campfin_unpaid_debts`.

## Example queries

Amounts per transaction type in 2025:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT transaction_type, count(*) AS transactions, round(sum(transaction_amount)) AS amount
FROM read_parquet(getvariable('base') || '/elections_politics/campfin_transactions/year=2025/campfin_transactions.parquet')
GROUP BY 1 ORDER BY 3 DESC;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `campfin_transactions-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/campaign-finance-reports/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
