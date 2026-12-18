# AGENTS.md — Taking Care of Business Trees Planted

Guidance for AI agents and LLMs working with this collection.

## Overview

Trees planted by the Department of Commerce's Taking Care of Business (TCB) program. Trees are planted in partnership with Philadelphia Parks and Recreation and are maintained by TCB partner organizations.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/tcb_trees/tcb_trees.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one tree planted on a commercial corridor through the Taking Care of Business program.

- `street_address` — the address. Many trees share one address.
- `site_id` — the site at the address, as text such as `1` or `1-S`.
- `common_name`, `species_latin_name` — the species, such as `Winter King Hawthorn`.
- `tree_dbh` — the trunk diameter. Most values are `2.0`.
- `loc_x`, `loc_y` — longitude and latitude.
- `plantingperiod` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT common_name, count(*) AS trees
FROM read_parquet(getvariable('base') || '/environment/tcb_trees/tcb_trees.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`tcb_trees.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/tcb-trees-planted/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
