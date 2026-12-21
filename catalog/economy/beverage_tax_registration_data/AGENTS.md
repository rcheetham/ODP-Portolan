# AGENTS.md — Philadelphia Beverage Tax Registered Distributors and Dealers

Guidance for AI agents and LLMs working with this collection.

## Overview

Businesses that registered as sweetened beverage distributors or dealers that file and pay the tax. It shows only those who consented to share their information publicly. The source says the data stopped receiving updates.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/beverage_tax_registration_data/beverage_tax_registration_data.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one business registered for the Philadelphia Beverage Tax. `registration_type` says whether it is a distributor or a dealer. Many businesses are outside Philadelphia.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `registration_type` — one of `Registered Distributor`, `Registered Dealer` or `Special Dealer`. `Registered Distributor` is most rows. Null on some rows.
- `doing_business_as_name` — such as `RITAS WATER ICE`, `Old Nelson Food` or `GROCERY STORE`. Null on some rows.
- `street_address` — such as `225 Varick St 301`, `7400 Roosevelt Blvd A103` or `1 50th Street L10`. Null on most rows.
- `city` — such as `Philadelphia`, `Brooklyn` or `Jersey city`. `Philadelphia` is most rows. Null on some rows.
- `state` — such as `PA`, `NJ` or `NY`. `PA` is most rows.
- `zip_code` — such as `19143`, `19134` or `19140`. Null on some rows.
- `phone_number` — such as `6102928683`, `2156033080` or `2156880435`. Null on some rows.
- `phone_extension` — such as `0`, `1` or `101`. `0` is most rows. Null on most rows.
- `website` — such as `franklinmunoz523@gmail.com`, `sundapa@gmail.com` or `vtolentino.av@gmail.com`. Null on most rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `registration_type`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "registration_type", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/beverage_tax_registration_data/beverage_tax_registration_data.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`beverage_tax_registration_data.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-beverage-tax-registered-distributors-and-dealers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
