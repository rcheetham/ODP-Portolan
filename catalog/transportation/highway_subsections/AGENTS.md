# AGENTS.md — Highway Subsections

Guidance for AI agents and LLMs working with this collection.

## Overview

The subsection layer was developed to aid the Highway Division in the planning, organizing, and maintaining of the streets within each of the fifty-six sections. Examples include: paving, snow removal, concrete maintenance, and the monitoring/repairing of ditches and potholes. This collection mirrors the `Highway_Subsections` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/highway_subsections/highway_subsections.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `distsectsub` — the district, section and subsection, such as `1H11` or `2F 2`. It is unique.
- `district` — the district, 1 to 6.
- `section` — a letter, `A` to `Q`.
- `subsection` — a number.
- `distsect` — the district and section, such as `1A`. It matches `highway_sections` after you remove the space there.
- `sectsub` — the section and subsection.
- `hwy_subsects_`, `hwy_subsects_id` — feature numbers from the source.
- `perimeter` — the perimeter from the source.
- `area`, `gis_streets_highway_subsections` — null on every row.

## Data quality & usage notes

Subsection numbers below 10 have a space before them in `distsectsub` and `sectsub`, such as `2F 2`. Keep the space when you match these codes.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT district, count(*) AS subsections
FROM read_parquet(getvariable('base') || '/transportation/highway_subsections/highway_subsections.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`highway_subsections.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/highway-subsections/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
