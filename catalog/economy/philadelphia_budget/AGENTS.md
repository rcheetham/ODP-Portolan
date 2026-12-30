# AGENTS.md — Philadelphia Budget Data

Guidance for AI agents and LLMs working with this collection.

## Overview

The City of Philadelphia's budget by fund, department and class, one file per fiscal year since fiscal 2016. A volunteer extracted it from the PDF files of the City's budget in brief. The column `stage` separates the proposed, adopted, estimated and actual amounts.

## Accessing the data

There is one Parquet file per fiscal year, at `year=<YYYY>/philadelphia_budget.parquet`.
Every file has the same columns. Read one year over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/philadelphia_budget/year=2027/philadelphia_budget.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/economy/philadelphia_budget/year=*/philadelphia_budget.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a
column in the file. A filter on `year` reads only the files that it needs.
This is a table without geometry.

## Schema & field notes

Each row is an amount for one stage, fund, department and class of a fiscal year.
The source has no data dictionary, so these notes come from the data.

- `fiscal_year` — the same as `year`.
- `stage` — `proposed`, `adopted`, `estimated` or `actual`. The refresh takes it from the name of the source file.
- `fund` — such as `General Fund` or `Water Fund`.
- `department`, `class` — such as `Police` and `Personal Services`.
- `tag_peoples_budget` — a category that the publisher adds, such as `Libraries`. The source's
  README says that its tags "better illustrate where the budget is spent".
- `total` — the amount in dollars.

## Data quality & usage notes

- Always filter on `stage`. A sum over stages counts the same money more than once.
- `estimated` and `actual` hold the General Fund only. `adopted` and `proposed` hold every
  fund. Filter on `fund = 'General Fund'` before you compare them.
- Not every year has every stage. The first example lists them.
- In `adopted` and `proposed`, a few departments have two rows with the same fund, category and class. Add them.
- A volunteer extracted the amounts from PDF files. Check an important number against the City's budget.
- The City publishes older operating budgets as tables of their own, such as
  [operating_budget_fy_2019_proposed](../operating_budget_fy_2019_proposed/AGENTS.md).
- The table has no geometry.

## Example queries

The stages of each year, with their totals:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, stage, count(DISTINCT fund) AS funds, sum(total) AS total
FROM read_parquet('s3://opendataphilly/odp-portolan/economy/philadelphia_budget/year=*/philadelphia_budget.parquet', hive_partitioning = true)
GROUP BY year, stage ORDER BY year, stage;
```

Adopted and actual General Fund amounts by department in one year:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT department,
       sum(total) FILTER (stage = 'adopted') AS adopted,
       sum(total) FILTER (stage = 'actual') AS actual,
       actual - adopted AS difference
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/economy/philadelphia_budget/year=2025/philadelphia_budget.parquet')
WHERE fund = 'General Fund'
GROUP BY department ORDER BY abs(difference) DESC NULLS LAST LIMIT 10;
```

## Versions

Each fiscal year is versioned on its own. A refresh reads a year again only
when its source file changed, and keeps the outgoing file of that year at
`versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `philadelphia_budget-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/acouch-philadelphia-budget-data/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
