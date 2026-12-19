# AGENTS.md — City Employee Earnings

Guidance for AI agents and LLMs working with this collection.

## Overview

Earnings for all City employees, including elected officials and Court staff, since 2019 up to the most recent quarter. This data does not necessarily represent current salaries of employees and is intended for informational purposes only.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/city_employee_earnings/city_employee_earnings.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Versions

`city_employee_earnings.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/city-employee-earnings/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
