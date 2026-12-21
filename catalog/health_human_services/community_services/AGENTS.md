# AGENTS.md — Community Services

Guidance for AI agents and LLMs working with this collection.

## Overview

A list of humanitarian resources within Philadelphia. Includes homeless shelters, health clinics, food pantries, soup kitchens, women and children shelters, etc.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/community_services/community_services.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Code for Philly's RAPper list of humanitarian resources. Each row is one organization and service. `LatLon` holds longitude then latitude as text. The table has no geometry column.

- `Id` — unique on every row, such as `1`.
- `Category` — such as `Emergency Shelter`, `Emergency Food` or `Medical`.
- `Organization Name` — such as `Chosen 300 Outreach Center`, `Mercy Hospice` or `St. John’s Hospice`.
- `Address` — such as `334 S 13th St, Philadelphia, PA 19107`, `907 Hamilton St, Philadelphia, PA 19123` or `1221 Race St, Philadelphia, PA 19107`.
- `Zip Code` — from `19050` to `19151`.
- `Days` — such as `Mon-Fri` or `24 hours`. Null on most rows.
- `Time: Open` — such as `12:00 PM`, `24 hours` or `6:00 PM`. Null on most rows.
- `Time: Close` — such as `5:00 PM`, `4:30 PM` or `4:30PM`. Null on most rows.
- `People Served` — such as `Women, Men, Families`, `Men` or `Women, Men`. Null on some rows.
- `Description` — Null on some rows.
- `Phone Number` — such as `(215) 985-1600`, `215-545-5153` or `215-563-7763`. Null on some rows.
- `LatLon` — such as `-75.1539064,39.9602961`, `-75.1599591,39.9560988` or `-75.1630715,39.9456382`.

## Data quality & usage notes

The table has no geometry.

`Time: Open` and `Time: Close` mix formats such as `4:30 PM` and `4:30PM`.

## Example queries

Rows per `Category`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "Category", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/community_services/community_services.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`community_services.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-services/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
