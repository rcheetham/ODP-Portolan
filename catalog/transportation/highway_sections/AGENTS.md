# AGENTS.md — Highway Sections

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer delineates the fifty-six sections of the Highway Division of the City of Philadelphia Streets Department. Sections can be aggregated into districts and subdivided into subsections.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/highway_sections/highway_sections.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `distsec` — the district and section with a space, such as `2 C`. It is unique. `distsect` holds the same value.

## Data quality & usage notes

`highway_subsections.distsect` writes the same codes without the space, such as `2C`. Remove the space for a join. Every section then matches.

## Example queries

Subsections per section:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT s.distsec, count(*) AS subsections
FROM read_parquet(getvariable('base') || '/transportation/highway_sections/highway_sections.parquet') s
JOIN read_parquet(getvariable('base') || '/transportation/highway_subsections/highway_subsections.parquet') u
  ON u.distsect = replace(s.distsec, ' ', '')
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`highway_sections.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/highway-sections/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
