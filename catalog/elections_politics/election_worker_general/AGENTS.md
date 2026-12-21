# AGENTS.md — Election Board Who Worked on Election Day

Guidance for AI agents and LLMs working with this collection.

## Overview

This data reflects which Election Board Officials worked on Election Day and received payment for their services.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/election_worker_general/election_worker_general.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one Election Board official who worked on Election Day and received payment. `ward` and `division` name the polling division. The table does not say which election it covers.

- `title_code` — such as `A`, `B` or `E`.
- `group_code` — such as `1`, `3` or `2`. `1` is most rows.
- `ward` — such as `39`, `40` or `21`.
- `division` — such as `1`, `7` or `10`.
- `last_name` — such as `JONES`, `WILLIAMS` or `SMITH`.
- `first_name` — such as `JOHN`, `MARY` or `MICHAEL`.
- `middle_initial` — such as `M` or `A`.
- `net_pay_amt` — from `0` to `30500`.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `title_code`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "title_code", count(*) AS n
FROM read_parquet(getvariable('base') || '/elections_politics/election_worker_general/election_worker_general.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`election_worker_general.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/election-board-who-worked-on-election-day/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
