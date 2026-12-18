# AGENTS.md — Community Engagement Hex Bins

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations of incidents and obfuscated constituent addresses processed through the Mayor's Office of Neighborhood and Community Engagement aggregated using the H3 resolution 9 hex bins for visualization for Philly Stat 360. Hex bin information: Average area: 1126125 square feet (about 0.04 sq miles) Average side length: 659 feet Average diameter: 1317 feet.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/hex_community_engagement/hex_community_engagement.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `grid_id` — the H3 resolution 9 cell. Every value matches `grid_id` in `h3_hex_grid_r9`.
- `constituents` — constituent addresses in the cell. The source obfuscates the addresses before it counts them.
- `issues` — incidents in the cell.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT grid_id, issues, constituents
FROM read_parquet(getvariable('base') || '/health_human_services/hex_community_engagement/hex_community_engagement.parquet')
ORDER BY issues DESC LIMIT 5;
```

## Versions

`hex_community_engagement.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/community-engagement-by-hex-bin/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
