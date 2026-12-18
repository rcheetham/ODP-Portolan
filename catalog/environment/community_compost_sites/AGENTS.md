# AGENTS.md — Community Compost Network Site

Guidance for AI agents and LLMs working with this collection.

## Overview

Community compost network sites located throughout the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/community_compost_sites/community_compost_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `site_name`, `address`, `zip_code` — the site. `city` and `state` are the same on every row.
- `compost_site_type` — `COMMUNITY_GARDEN`, `SCHOOL` or `FARM`.
- `access_information` — who may use the site, such as `Open to the public.`.
- `site_description` — where the bins are.
- `contact_email`, `contact_website` — contact details. `N/A` marks a missing value.
- `site_status` — `ACTIVE` on every row.
- `council_district` — the City Council district, as text.
- `comments` — such as `Locked site.`, on two rows.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT site_name, address, access_information
FROM read_parquet(getvariable('base') || '/environment/community_compost_sites/community_compost_sites.parquet')
WHERE access_information LIKE 'Open to the public%';
```

## Versions

`community_compost_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-compost-network-site/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
