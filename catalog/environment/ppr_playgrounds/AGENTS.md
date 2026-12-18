# AGENTS.md — PPR Playgrounds

Guidance for AI agents and LLMs working with this collection.

## Overview

Displays the locations of playgrounds within PPR Boundaries. Playgrounds ARE designated as similar age range equipment within a definable distance (not each piece of equipment).

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_playgrounds/ppr_playgrounds.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one playground structure. A park can have several.

- `park_name` — the park.
- `age_range` — `5_12_YEARS`, `2_5_YEARS`, `2_12_YEARS`, `UNKNOWN` or blank.
- `date_installed` — the install date. Null on about half of rows.
- `comments` — such as `Renovated in 2022` or `Has shade structure`.
- `data_source` — null on every row.

## Example queries

Playgrounds installed per year:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(date_installed) AS year, count(*) AS playgrounds
FROM read_parquet(getvariable('base') || '/environment/ppr_playgrounds/ppr_playgrounds.parquet')
WHERE date_installed IS NOT NULL
GROUP BY 1 ORDER BY 1 DESC LIMIT 10;
```

## Versions

`ppr_playgrounds.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-playgrounds/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
