# AGENTS.md — Registered Community Gardens

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of community gardens throughout the City of Philadelphia that are registered with the Philadelphia Parks and Recreation's Urban Agriculture Team.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/registered_community_gardens/registered_community_gardens.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `garden_name`, `park_name`, `address`, `city`, `zip_code` — the garden. One garden is in Lafayette Hill.
- `garden_alias` — another name, on some rows.
- `garden_description` — free text.
- `hours_sunday` to `hours_saturday` — opening hours, or `N/A`.
- `contact_email`, `contact_website` — contact details. Some emails start with a space.
- `garden_status` — `ACTIVE` on every row. `ppr_land` — `Y` on every row.
- `council_district` — as text. `N/A` on some rows.

## Example queries

Gardens with posted hours:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT garden_name, hours_saturday
FROM read_parquet(getvariable('base') || '/environment/registered_community_gardens/registered_community_gardens.parquet')
WHERE hours_saturday <> 'N/A';
```

## Versions

`registered_community_gardens.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/registered-community-gardens/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
