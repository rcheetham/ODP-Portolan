# AGENTS.md — Highway Subsections (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

The subsection layer was developed to aid the Highway Division in the planning, organizing, and maintaining of the streets within each of the fifty-six sections. Examples include: paving, snow removal, concrete maintenance, and the monitoring/repairing of ditches and potholes. This collection mirrors the `Highway_Subsections_arc` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/highway_subsections_arc/highway_subsections_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one piece of a highway subsection boundary.

- `DISTRICT`, `SECTION`, `SUBSECTION`, `DISTSECT`, `DISTSECTSUB`, `SECTSUB` — subsection codes, as in `highway_subsections`.
- `BORDER` — `0` or `1`.
- `HWY_BND` — `1`, `2` or `3`. Every line with `BORDER` `1` has `HWY_BND` `1`. The source does not define the codes.
- `SEG_ID`, `F_NAME`, `ST_CODE` — the street centerline segment, street name and street code that the line follows. `0` and a blank name mean that the line follows no street. Most nonzero `SEG_ID` values match `street_centerline`.
- `F_SOURCE` — a one-letter source code: `S`, `H` or `O`.
- `FNODE_`, `TNODE_`, `LPOLY_`, `RPOLY_`, `LENGTH`, `HWY_SUBSECTS_`, `HWY_SUBSECTS_ID` — topology fields from the source.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT HWY_BND, count(*) AS lines
FROM read_parquet(getvariable('base') || '/transportation/highway_subsections_arc/highway_subsections_arc.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`highway_subsections_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/highway-subsections/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
