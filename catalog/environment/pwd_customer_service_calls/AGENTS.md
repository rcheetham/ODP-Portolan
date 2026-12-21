# AGENTS.md — PWD Customer Service Calls

Guidance for AI agents and LLMs working with this collection.

## Overview

Every call received by the Customer Information Unit for issues like open hydrants, cave ins, and more. Calls are categorized as to the type of issue at hand.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_customer_service_calls/pwd_customer_service_calls.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row counts the calls of one type that the Water Department's Customer Information Unit received in one month.

- `year` — one of `2015` or `2014`. `2015` is most rows.
- `month` — such as `7`, `8` or `9`.
- `call_count` — from `0` to `12509`.
- `disposition` — such as `ABATEMENT`, `AMR` or `Agency Receivables`.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

## Versions

`pwd_customer_service_calls.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-customer-service-calls/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
