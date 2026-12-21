# AGENTS.md — Philadelphia Land Bank Projects

Guidance for AI agents and LLMs working with this collection.

## Overview

Projects and properties that the Philadelphia Land Bank has been asked to sell or transfer, followed from the Board agenda to the closing. Build Philly Now compiles the data from Land Bank Board agendas, meeting packages and minutes, City Council resolutions, recorded deeds and Land Bank settlement records, and updates it when new meeting records arrive, usually monthly.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/land_bank_projects/land_bank_projects.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Build Philly Now's Land Bank Watch tracks Land Bank properties and projects from board agendas, Council resolutions and deeds. Each row is one project. `project_id` joins to `project_ids` in `land_bank_properties`.

- `project_id` — unique on every row.
- `page_path` — unique on every row.
- `name` — such as `Neighborhood Gardens Trust`, `Civetta Property Group, LLC` or `Philadelphia Housing Authority`. Null on some rows.
- `status` — such as `Closed`, `Board approved` or `Pending or unknown`. `Closed` is most rows.
- `kind` — one of `development` or `transfer_only`. `development` is most rows.
- `tracks` — such as `side_yard`, `unsolicited_affordable` or `garden`. Null on some rows.
- `properties` — from `0` to `80`.
- `properties_closed` — from `0` to `79`.
- `units_sold` — from `1` to `89`. Null on most rows.
- `council_districts` — such as `7`, `5` or `3`. Null on some rows.
- `neighborhoods` — such as `West Kensington`, `Hartranft` or `Strawberry Mansion`. Null on some rows.
- `zip_codes` — such as `19133`, `19104` or `19122`. Null on some rows.
- `rcos` — such as `19th Ward Committee RCO; HACE CDC`. Null on some rows.
- `applicants` — such as `Neighborhood Gardens Trust` or `BMK Properties, LLC`. Null on some rows.
- `developers` — such as `Neighborhood Gardens Trust`, `Civetta Property Group, LLC` or `BMK Properties, LLC`. Null on some rows.
- `first_board_hearing` — from 2019 to 2026. Null on some rows.
- `last_activity` — from 2017 to 2026.
- `last_outcome` — such as `approved`, `tabled` or `removed_from_agenda`. `approved` is most rows. Null on some rows.
- `missing_steps` — such as `0`, `2` or `1`. `0` is most rows.
- `median_days_approval_to_closing` — from `45` to `2047`. Null on most rows.
- `properties_on_bpn_turn_the_key_list` — such as `0`, `1` or `2`. `0` is most rows.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `status`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "status", count(*) AS n
FROM read_parquet(getvariable('base') || '/property/land_bank_projects/land_bank_projects.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`land_bank_projects.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-land-bank-projects-and-properties/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
