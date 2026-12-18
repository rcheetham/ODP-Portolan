# AGENTS.md — Urban Agriculture Projects

Guidance for AI agents and LLMs working with this collection.

## Overview

Urban agriculture projects located within Philadelphia Parks and Recreation sites.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_urban_agriculture_projects/ppr_urban_agriculture_projects.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `project_name` — the project, such as `Carousel House Farm`. It is unique.
- `park_name`, `address`, `zip_code` — the location.
- `project_alias` — another name, on two rows.
- `site_description`, `public_hours`, `comments` — free text.
- `program` — the agreement, such as `FPHPT Lease`. `N/A` on most rows.
- `contact_email`, `contact_website` — contact details. `N/A` marks a missing value.
- `project_status` — `ACTIVE` on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT project_name, park_name, public_hours
FROM read_parquet(getvariable('base') || '/environment/ppr_urban_agriculture_projects/ppr_urban_agriculture_projects.parquet')
ORDER BY 1;
```

## Versions

`ppr_urban_agriculture_projects.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-urban-agriculture-projects/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
