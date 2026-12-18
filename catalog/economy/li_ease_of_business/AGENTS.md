# AGENTS.md — Licenses and Inspections Ease of Business

Guidance for AI agents and LLMs working with this collection.

## Overview

This table provides review times for L&I plan reviews. This does not reflect total permit review times, only L&I-specific review times.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_ease_of_business/li_ease_of_business.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one permit and its plan review times. The table has no geometry.

- `permitnumber`, `posse_jobid` — the permit. Two permits appear twice. Most permit numbers match `permitnumber` in `li_permits`.
- `permittype`, `typeofwork` — such as `Residential Building` and `Addition and/or Alteration`.
- `commercialorresidential` — `Commercial` or `Residential`. Null on some rows.
- `occupancytype` — the building code occupancy, such as `R-3 Residential (1 or 2 Dwellings)`. Null on about half of rows.
- `number_of_reviews`, `number_of_on_time_reviews` — review cycles, and those done on time.
- `average_review_time`, `total_review_time` — review days.
- `total_time_to_approval` — days from submission to approval.
- `submitted_date`, `last_review_date`, `permitissuedate` — the dates of the process. Issue dates start in 2021.
- `variance` — `Y` when the permit needed a zoning variance.
- `reviewtype` — `Standard Review`, `Accelerated Review` or `Comply with EZ Standard`.

## Data quality & usage notes

The `li_permits` collection is split by year. Read the year files from 2021 onward for a join.

## Example queries

Median days to approval by permit type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT permittype, count(*) AS permits, median(total_time_to_approval) AS median_days
FROM read_parquet(getvariable('base') || '/economy/li_ease_of_business/li_ease_of_business.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`li_ease_of_business.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-ease-of-business/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
