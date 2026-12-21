# AGENTS.md — Economic Opportunity Plans (Private and Nonprofit)

Guidance for AI agents and LLMs working with this collection.

## Overview

Economic Opportunity Plans (EOP) of City contracts and projects. The OpenDataPhilly record gives no other description. This collection mirrors the `eop_private_np` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/eop_private_np/eop_private_np.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one contract or project with an Economic Opportunity Plan. The plan sets goals for the shares of work that go to minority-owned (MBE), women-owned (WBE) and combined (M/WBE) businesses. This table holds private and nonprofit projects. The goal and actual columns are percentages of the work.

- `project_name` — unique on every row, such as `1200 CHESTNUT STREET`.
- `budget` — from `0.38` to `1200`. Null on some rows.
- `eop_status` — such as `CLOSED`, `ACTIVE` or `PLANNING`.
- `project_owner` — such as `UNIVERSITY OF PENNSYLVANIA` or `TEMPLE UNIVERSITY`.
- `prime` — such as `LF DRISCOLL` or `INTECH`.
- `eop_date` — such as `12/8/2011` or `2/18/2014`.
- `goal_mbe_low` — such as `15`, `25` or `20`. Null on some rows.
- `goal_mbe_high` — such as `25`, `20` or `30`. `25` is most rows. Null on some rows.
- `goal_wbe_low` — such as `10.00`, `5.00` or `7.00`. `10.00` is most rows.
- `goal_wbe_high` — such as `15.00`, `10.00` or `7.00`.
- `goal_m_wbe` — such as `25.00`, `30.00` or `35.00`.
- `actual_mbe` — such as `NO DATA` or `18.00`.
- `actual_wbe` — such as `NO DATA`, `10.00` or `13.00`.
- `actual_m_wbe` — such as `NO DATA`, `27.00` or `32.00`.
- `update_date` — one of `11/03/2015 06:00:13 AM` or `11/03/2015 06:00:10 AM`. `11/03/2015 06:00:13 AM` is most rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

Some numeric columns hold the text `NO DATA`. Cast them with `TRY_CAST`, which turns `NO DATA` into null.

## Example queries

Rows per `goal_wbe_low`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "goal_wbe_low", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/eop_private_np/eop_private_np.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`eop_private_np.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/economic-opportunity-plans/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
