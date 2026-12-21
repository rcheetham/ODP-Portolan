# AGENTS.md — Philadelphia Land Bank Properties

Guidance for AI agents and LLMs working with this collection.

## Overview

Projects and properties that the Philadelphia Land Bank has been asked to sell or transfer, followed from the Board agenda to the closing. Build Philly Now compiles the data from Land Bank Board agendas, meeting packages and minutes, City Council resolutions, recorded deeds and Land Bank settlement records, and updates it when new meeting records arrive, usually monthly.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/land_bank_properties/land_bank_properties.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Build Philly Now's Land Bank Watch tracks Land Bank properties and projects from board agendas, Council resolutions and deeds. Each row is one property. `opa_account_number` is the OPA account number of the parcel.

- `opa_account_number` — unique on every row, such as `011136000`.
- `page_path` — unique on every row, such as `/landbankwatch/lot/011136000`.
- `address` — such as `8712 FRANKFORD AVE`, `1334 S 30TH ST` or `1520 W VENANGO ST`. Null on some rows.
- `status` — such as `Named in a Council resolution only` or `Closed`.
- `entered_land_bank_via` — such as `RDA`, `private or other` or `PHDC/PHA/other public`. `RDA` is most rows. Null on some rows.
- `council_districts` — such as `5`, `7` or `3`. Null on some rows.
- `neighborhoods` — such as `West Kensington`, `Hartranft` or `North Central`. Null on some rows.
- `zip_codes` — from `19103` to `19154`. Null on some rows.
- `rcos` — such as `19th Ward Committee RCO` or `19th Ward Committee RCO; HACE CDC`. Null on some rows.
- `project_ids` — Null on most rows.
- `deed_to_redevelopment_authority` — from 1969 to 2026. Null on most rows.
- `deed_into_land_bank` — from 1970 to 2026. Null on some rows.
- `first_board_agenda` — from 2020 to 2026. Null on most rows.
- `first_board_approval` — from 2019 to 2026. Null on most rows.
- `board_approval_withdrawn_reason` — one of `council_not_introduced` or `developer_default`. `council_not_introduced` is most rows. Null on most rows.
- `closing_date` — from 2017 to 2026. Null on most rows.
- `council_resolutions` — such as `150929`, `160423` or `160083`. Null on most rows.
- `missing_steps` — Null on most rows.
- `days_agenda_to_approval` — from `0` to `1155`. Null on most rows.
- `days_approval_to_council` — from `2` to `1150`. Null on most rows.
- `days_council_to_closing` — from `40` to `1828`. Null on most rows.
- `days_approval_to_closing` — from `13` to `2047`. Null on most rows.
- `on_bpn_turn_the_key_list` — `True` on every row that has a value. Null on most rows.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `status`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "status", count(*) AS n
FROM read_parquet(getvariable('base') || '/property/land_bank_properties/land_bank_properties.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`land_bank_properties.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-land-bank-projects-and-properties/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
