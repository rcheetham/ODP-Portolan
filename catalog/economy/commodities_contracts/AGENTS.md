# AGENTS.md — Commodities Contracts

Guidance for AI agents and LLMs working with this collection.

## Overview

Contracts that the City of Philadelphia's Procurement Department bid and awarded for supplies, equipment, non-professional services and public works, for fiscal 2014 to the first quarter of fiscal 2016. Each file has the contracts that were renewed or received payment in one fiscal quarter.

## Accessing the data

There is one Parquet file per fiscal quarter, at `year=<YYYY-QN>/commodities_contracts.parquet`.
Every file has the same columns. Read one quarter over HTTPS:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/commodities_contracts/year=2016-Q1/commodities_contracts.parquet'
) LIMIT 5;
```

Read every quarter at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/economy/commodities_contracts/year=*/commodities_contracts.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` is text, such as `2016-Q1`. It comes from the directory name, not from a
column in the file. A filter on `year` reads only the files that it needs.
This is a table without geometry.

## Schema & field notes

Each row is one contract in one quarter. `Bid_Number` and `Contract_Number` together
are unique in a quarter. `2015-Q1` is the first quarter of fiscal 2015, July to September 2014. The City's [field descriptions](https://github.com/CityOfPhiladelphia/contracts/blob/gh-pages/commodities/data/README.md)
define the columns, and `table:columns` in `collection.json` repeats the definitions.

- `Contract_Type` — `PW` for public works. `SSE` for supplies, equipment and non-professional services.
- `Department_Name` — the department of a public works contract. Nearly every `SSE` contract
  has `SS&E` here. The City says that a department name "is not available for SS&E contracts".
- `Contract_Amount` — the City describes it as "The maximum possible value of the contract."
- `Total_Transactions` — the payments of the quarter only.
- `Total_Contract_Months`, `Remaining_Contract_Months` — null for `PW` contracts.
  `Remaining_Contract_Months` starts with `2015-Q2` and is null in earlier quarters.
- `End_Date` — null for most `PW` contracts.

## Data quality & usage notes

- A contract has a row in each quarter with a renewal or a payment. Add `Total_Transactions`
  over the quarters for what the City paid. Do not add `Contract_Amount`, because it repeats.
- `Total_Transactions` leaves out payments before the first file and after the last one.
- The names in `Vendor_Name` are as the source spells them.
- The table has no geometry.

## Example queries

The vendors with the most payments over every quarter:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT Vendor_Name, sum(Total_Transactions) AS paid, count(DISTINCT Contract_Number) AS contracts
FROM read_parquet('s3://opendataphilly/odp-portolan/economy/commodities_contracts/year=*/commodities_contracts.parquet', hive_partitioning = true)
GROUP BY Vendor_Name ORDER BY paid DESC LIMIT 10;
```

Public works payments in one quarter, by department:

```sql
INSTALL httpfs; LOAD httpfs;

SELECT Department_Name, count(*) AS contracts, sum(Total_Transactions) AS paid
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/economy/commodities_contracts/year=2016-Q1/commodities_contracts.parquet')
WHERE Contract_Type = 'PW'
GROUP BY Department_Name ORDER BY paid DESC;
```

## Versions

Each fiscal quarter is versioned on its own. A refresh reads a quarter again only
when its source file changed, and keeps the outgoing file of that quarter at
`versions/<YYYY-QN>/<version>.parquet`. `collection.json` lists each quarter as an
asset named `commodities_contracts-<YYYY-QN>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/commodities-contracts/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
