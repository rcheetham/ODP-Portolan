# AGENTS.md — Tree Inventory (latest year)

Guidance for AI agents and LLMs working with this collection.

## Overview

An inventory of the trees within the City of Philadelphia, from Philadelphia Parks and Recreation. The publisher releases a new snapshot each year. This collection mirrors the latest year only.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_tree_inventory/ppr_tree_inventory.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `tree_name` — the botanical and common name in one string, such as `"ACER RUBRUM - RED MAPLE"`. Split on `' - '` for the two parts.
- `tree_dbh` — trunk diameter at breast height, in inches. Some values are zero or negative. Treat those as missing.
- `year` — the inventory year, a string.
- `loc_x`, `loc_y` — longitude and latitude, the same position as `geometry`.

## Data quality & usage notes

The publisher releases a new inventory each year as a separate service. This collection mirrors the latest year only. `year` tells you which inventory you have. Earlier years are on the OpenDataPhilly page.

## Example queries

The most common species:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT split_part(tree_name, ' - ', 2) AS common_name, count(*) AS trees
FROM read_parquet(getvariable('base') || '/environment/ppr_tree_inventory/ppr_tree_inventory.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

Trees per 2024 council district:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT c.district, count(*) AS trees
FROM read_parquet(getvariable('base') || '/environment/ppr_tree_inventory/ppr_tree_inventory.parquet') t
JOIN read_parquet(getvariable('base') || '/boundaries/council_districts_2024/council_districts_2024.parquet') c ON ST_Contains(c.geometry, t.geometry)
GROUP BY 1 ORDER BY c.district::INT;
```

## Versions

`ppr_tree_inventory.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is yearly ([source](https://opendataphilly.org/datasets/philadelphia-tree-inventory/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
