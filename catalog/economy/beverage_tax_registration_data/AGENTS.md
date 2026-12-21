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

## Versions

`beverage_tax_registration_data.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-beverage-tax-registered-distributors-and-dealers/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
