# AGENTS.md — Economic Opportunity Plans (OHCD and PIDC)

Guidance for AI agents and LLMs working with this collection.

## Overview

Economic Opportunity Plans (EOP) of City contracts and projects. The OpenDataPhilly record gives no other description. This collection mirrors the `eop_ohcd_pidc` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/eop_ohcd_pidc/eop_ohcd_pidc.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one contract or project with an Economic Opportunity Plan. The plan sets goals for the shares of work that go to minority-owned (MBE), women-owned (WBE) and combined (M/WBE) businesses. This table holds the projects of OHCD and PIDC.

- `project_name` — unique on every row, such as `1122-30 HALL STREET`.
- `cost_millions` — such as `NO DATA` or `0.19`.
- `status` — such as `CLOSED`, `PLANNING` or `ACTIVE`. `CLOSED` is most rows.
- `committed_mbe` — such as `18`, `NO DATA` or `0`.
- `committed_wbe` — such as `7`, `NO DATA` or `0`.
- `committed_m_wbe` — such as `25`, `0` or `18`.
- `committed_to_m_wbe_millions` — such as `0.00`, `NO DATA` or `0.05`.
- `actual_mbe` — such as `NO DATA` or `12`.
- `actual_wbe` — such as `NO DATA` or `0`.
- `actual_m_wbe` — such as `NO DATA` or `100`.
- `update_date` — one of `11/03/2015 06:00:14 AM`, `11/03/2015 06:00:15 AM` or `11/03/2015 06:00:13 AM`. `11/03/2015 06:00:14 AM` is most rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

Some numeric columns hold the text `NO DATA`. Cast them with `TRY_CAST`, which turns `NO DATA` into null.

## Example queries

Rows per `status`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "status", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/eop_ohcd_pidc/eop_ohcd_pidc.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`eop_ohcd_pidc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/economic-opportunity-plans/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
