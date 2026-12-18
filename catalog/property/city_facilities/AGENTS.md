# AGENTS.md — City Facilities (Master Facilities Database)

Guidance for AI agents and LLMs working with this collection.

## Overview

An inventory of buildings and other fixed assets owned, leased, or operated by the City of Philadelphia including buildings, structures, and properties (not including surplus properties). Also known as the Master Facilities Database.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/city_facilities/city_facilities.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one City asset, such as a building, a playground or a court.

- `asset_id` — the asset. A few values repeat.
- `asset_name`, `asset_addr` — the asset and its address.
- `site_name`, `site_code` — the site the asset belongs to, such as `East Fairmount Park`.
- `asset_group1`, `asset_group2`, `asset_type`, `asset_subtype1`, `asset_subtype2` — category codes such as `A11`, `B1` and `C42`.
- `asset_subt1_desc` — the label for `asset_subtype1`, such as `Playground Equipment`.
- `opa_id`, `opa_addr`, `opa_owner` — the OPA property. Most `opa_id` values match `parcel_number` in `opa_properties_public`. Some hold other text, such as `PPR`.
- `cityowned` — `Y`, `N`, `PHA`, or a lowercase `y`.
- `cityuse_desc` — `Owned`, `Leased`, `Lessor` or `Lessee`.
- `occupant`, `maintainedby` — such as `PPR` or `DPP`.
- `buildingid`, `primarysite_id`, `secondarysite_id`, `sharebldg_assetid`, `sharebldg_note` — links between assets on one site.
- `site_acres` — the site area.
- `status` — `A` or `I`. `not_public` — `Y` for assets not open to the public.
- `editnote1`, `editdate`, `editsource`, `editor` — editing history. Edits run from 2011 to 2022.

## Data quality & usage notes

- Use `asset_subt1_desc` to filter by kind. The code columns have no labels in this table.
- `primarysite_id` values can start with a space. Trim them before a join.
- Compare `cityowned` in upper case.

## Example queries

The most common asset kinds:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT asset_subt1_desc, count(*) AS assets
FROM read_parquet(getvariable('base') || '/property/city_facilities/city_facilities.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`city_facilities.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/city-facilities-master-facilities-database/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
