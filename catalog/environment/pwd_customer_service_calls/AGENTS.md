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

## Versions

`pwd_customer_service_calls.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-customer-service-calls/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
