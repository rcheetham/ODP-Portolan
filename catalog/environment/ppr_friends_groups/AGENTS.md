# AGENTS.md — PPR Friends Group

Guidance for AI agents and LLMs working with this collection.

## Overview

Friends groups registered with the Philadelphia Parks and Recreation Stewardship team.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_friends_groups/ppr_friends_groups.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one Friends group for a park.

- `friends_group_name` — the group. One name appears twice. Some values end with a space.
- `public_name`, `parent_name` — the park and its parent park.
- `address`, `zip_code` — the location. `<Null>` and empty strings occur.
- `contact_email` — most rows give the PPR stewardship address.
- `contact_website` — the group website, on some rows.
- `ppr_prog_district`, `ppr_ops_district`, `council_district`, `police_district` — districts as text.
- `comments` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ppr_ops_district, count(*) AS groups
FROM read_parquet(getvariable('base') || '/environment/ppr_friends_groups/ppr_friends_groups.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`ppr_friends_groups.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-friends-group/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
