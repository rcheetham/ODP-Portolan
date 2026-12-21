# AGENTS.md — Economic Opportunity Plans (Aviation, Public Property, Streets and Water)

Guidance for AI agents and LLMs working with this collection.

## Overview

Economic Opportunity Plans (EOP) of City contracts and projects. The OpenDataPhilly record gives no other description. This collection mirrors the `eop_avi_nonpubworks_pubprop_streets_water` table of the dataset.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/eop_avi_nonpubworks_pubprop_streets_water/eop_avi_nonpubworks_pubprop_streets_water.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one contract or project with an Economic Opportunity Plan. The plan sets goals for the shares of work that go to minority-owned (MBE), women-owned (WBE) and combined (M/WBE) businesses. This table holds the contracts of Aviation, Public Property, Streets and Water. Amounts are in millions of dollars.

- `type` — such as `WATER`, `PUBLIC PROPERTY` or `STREETS`.
- `bid_no` — such as `TRANSFER & DISPOSAL SERVICES`, `2054` or `2057`.
- `eop_fiscal_year` — such as `2015`, `2012` or `2014`.
- `status` — such as `ACTIVE`, `CLOSED` or `PLANNING`.
- `prime` — such as `SERAVALLI, INC.`, `AP CONSTRUCTION` or `CARUSONE CONSTRUCTION, INC.`.
- `contract_value_millions` — from `0` to `39.97`.
- `paid_to_date_millions` — from `0` to `36.72`.
- `committed_to_mbe_millions` — from `0` to `12.72`.
- `committed_to_wbe_millions` — from `0` to `8.84`.
- `committed_to_m_wbe_millions` — from `0` to `15.75`.
- `paid_to_mbe_millions` — from `0` to `23`.
- `paid_to_mbe` — such as `NO DATA`, `0.00` or `100.00`.
- `paid_to_wbe_millions` — from `0` to `7.58`.
- `paid_to_wbe` — such as `NO DATA`, `0.00` or `100.00`.
- `paid_to_m_wbe_millions` — from `0` to `23`.
- `update_date` — one of `11/03/2015 06:00:17 AM`, `11/03/2015 06:00:16 AM` or `11/03/2015 06:00:15 AM`. `11/03/2015 06:00:17 AM` is most rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

Some numeric columns hold the text `NO DATA`. Cast them with `TRY_CAST`, which turns `NO DATA` into null.

## Example queries

Rows per `eop_fiscal_year`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "eop_fiscal_year", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/eop_avi_nonpubworks_pubprop_streets_water/eop_avi_nonpubworks_pubprop_streets_water.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`eop_avi_nonpubworks_pubprop_streets_water.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/economic-opportunity-plans/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
