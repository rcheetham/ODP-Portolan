# AGENTS.md — Professional Services Contracts

Guidance for AI agents and LLMs working with this collection.

## Overview

The City of Philadelphia's professional services contracts, one file per fiscal quarter from the last quarter of fiscal 2013 to the end of fiscal 2020. Each row is a contract term with its vendor, department, subject, dates, amount and the payments to date.

## Accessing the data

There is one Parquet file per fiscal quarter, at `year=<YYYY-QN>/professional_services_contracts.parquet`.
Every file has the same columns. Read one quarter over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/professional_services_contracts/year=2020-Q4/professional_services_contracts.parquet'
) LIMIT 5;
```

Read every quarter at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/economy/professional_services_contracts/year=*/professional_services_contracts.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` is text, such as `2020-Q4`. It comes from the directory name, not from a
column in the file. A filter on `year` reads only the files that it needs.
This is a table without geometry.

## Schema & field notes

Each row is one contract term in one quarter. `2015-Q1` is the first quarter of fiscal 2015, July to September 2014.
The City's [field descriptions](https://github.com/CityOfPhiladelphia/contracts/blob/gh-pages/professional-services/data/README.md) define the columns,
and `table:columns` in `collection.json` repeats the definitions.

- `original_contract_id` — the contract. It stays the same over renewals and amendments.
- `current_item_id` — the renewal or amendment. A few of them have more than one row in a quarter.
- `amt` — the amount of this renewal or amendment, not of the whole contract. A negative
  amount means that "the amendment reduced the amount of the prior contract term."
- `tot_payments` — all payments to date for the term, not the payments of the quarter.
- `exempt_status`, `adv_or_exempt`, `profit_status` — null before `2015-Q1`, when the source
  did not have them. The City's field descriptions do not define them.
- `exempt_status` — a code. The source writes the same code with and without a leading zero, such as `01` and `1`.

## Data quality & usage notes

- A contract repeats in each quarter of its term. Do not add `amt` or `tot_payments` over
  quarters. Use one quarter, or keep the newest row of each `current_item_id`.
- `tot_payments` can be more than `amt`. The field descriptions give the reasons.
- `department_name` changes between quarters, in capitals and in the name itself. Use `upper()`
  before you group over quarters.
- The [README](README.md) lists the source errors that the refresh corrects. The four `2013-Q4` items without an
  `end_dt` also have no amount and no payments.
- The table has no geometry.

## Example queries

The departments with the largest contract amounts in one quarter:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT department_name, count(*) AS items, sum(amt) AS amount, sum(tot_payments) AS paid_to_date
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/economy/professional_services_contracts/year=2020-Q4/professional_services_contracts.parquet')
GROUP BY department_name ORDER BY amount DESC LIMIT 10;
```

The newest row of each contract item over every quarter, then the payments by vendor:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

WITH newest AS (
  SELECT * FROM read_parquet('s3://opendataphilly/odp-portolan/economy/professional_services_contracts/year=*/professional_services_contracts.parquet', hive_partitioning = true)
  QUALIFY rank() OVER (PARTITION BY current_item_id ORDER BY year DESC) = 1
)
SELECT vendor, count(DISTINCT original_contract_id) AS contracts, sum(tot_payments) AS paid
FROM newest GROUP BY vendor ORDER BY paid DESC LIMIT 10;
```

## Versions

Each fiscal quarter is versioned on its own. A refresh reads a quarter again only
when its source file changed, and keeps the outgoing file of that quarter at
`versions/<YYYY-QN>/<version>.parquet`. `collection.json` lists each quarter as an
asset named `professional_services_contracts-<YYYY-QN>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/professional-services-contracts/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
