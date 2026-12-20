# AGENTS.md — Campaign Finance: Contributions

Guidance for AI agents and LLMs working with this collection.

## Overview

Campaign finance reports from 2019 to the present, filed by candidates and political committees for Philadelphia elections, about their contributions, expenditures and debt. This collection holds the contributions table.

## Accessing the data

The rows are split into one Parquet file per year of `transaction_date`, at
`year=<YYYY>/campfin_contributions.parquet`. Read one year over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/campfin_contributions/year=2025/campfin_contributions.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/elections_politics/campfin_contributions/year=*/campfin_contributions.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `transaction_date`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/). Several columns are "Not currently populated", and they are null on every row.

- `transaction_id` — the contribution. It is unique in each year file. Each one is also a row in `campfin_transactions`.
- `transaction_type` — `Monetary Contributions`, `Other Receipts`, `Unitemized Monetary Contributions`, `In-Kind Contributions` or `Unitemized In-Kind Contributions`.
- `transaction_date` — as the filer reported it. It sets the year file.
- `transaction_amount` — the amount. Small amounts, such as `5`, `10` and `25`, are the most common.
- `donor_name`, `donor_type` and the other `donor_*` columns — who gave. `donor_occupation` and the `donor_employer_*` columns hold what the filer reported.
- `filer_*`, `candidate_*`, `report_*`, `election_type` — as in `campfin_expenditures`.

## Data quality & usage notes

The data runs from 2019. Payment processors such as ActBlue and Stripe appear as donors on many rows. Unitemized contributions are totals, not one gift each.

## Example queries

The filers that received the most in 2025:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT filer_name, count(*) AS contributions, round(sum(transaction_amount)) AS amount
FROM read_parquet(getvariable('base') || '/elections_politics/campfin_contributions/year=2025/campfin_contributions.parquet')
GROUP BY 1 ORDER BY 3 DESC
LIMIT 20;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `campfin_contributions-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/campaign-finance-reports/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
