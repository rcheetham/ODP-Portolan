# AGENTS.md — Taking Care of Business (TCB) Clean Corridors Program

Guidance for AI agents and LLMs working with this collection.

## Overview

Philadelphia Taking Care of Business (PHL TCB) Clean Corridors Program funds community-based nonprofits to sweep sidewalks and remove litter within neighborhood commercial corridors. PHL TCB seeks to 1-Maintain clean commercial districts, 2-Promote the economic success of neighborhood businesses by creating an inviting environment for shoppers, 3-Create work opportunities for Philadelphians, 4-Grow the capacity of local small businesses and organizations that provide cleaning services.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/tcb_clean_corridors/tcb_clean_corridors.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One row is one street block that a Taking Care of Business cleaning organization covers.

- `cleaningar` — the cleaning area, such as `10th Street: Carpenter St to ...`.
- `cleaningco` — the corridor name. Most rows hold a single space, and some are null.
- `organizati` — the cleaning organization. `website` is its site.
- `dist_name` — the area of the city, such as `North` or `West and Southwest`.
- `block_id` — the street block. A few blocks appear twice.
- `hundred_bl` — the hundred block, such as `600 N BROAD ST`.

## Data quality & usage notes

Use `cleaningar` or `organizati` to group rows. `cleaningco` is blank on most rows.

## Example queries

Blocks for each organization:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT organizati, count(*) AS blocks
FROM read_parquet(getvariable('base') || '/economy/tcb_clean_corridors/tcb_clean_corridors.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`tcb_clean_corridors.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/taking-care-of-business/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
