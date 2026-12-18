# AGENTS.md — Sanitation Collection Day Boundary (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

The data is used to determine the day of sanitation collection (rubbish and recycling) for a given location and set of households in the City of Philadelphia. The file is also used to aggregate data such as households, tonnage, and mileage. This collection mirrors the `Rubbish_Recyc_Coll_Bnd_Arcs` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/collection_day_boundaries_arc/collection_day_boundaries_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one piece of a collection area boundary.

- `sandis`, `collday`, `secondary_rubbish_day` — the area on the line, as in `collection_day_boundaries`. `sandis` is blank or null on every line where `border` is `1`.
- `border` — `0`, `1`, `2` or `5`. The source does not define it.
- `seg_id`, `f_name`, `st_code` — the street centerline segment, street name and street code that the line follows. `0` and a blank name mean that the line follows no street.
- `f_source` — a one-letter source code: `S`, `H` or `O`. The City does not define the codes.
- `sanarea` — null on every row.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT border, count(*) AS lines
FROM read_parquet(getvariable('base') || '/environment/collection_day_boundaries_arc/collection_day_boundaries_arc.parquet')
GROUP BY 1 ORDER BY 1;
```

## Versions

`collection_day_boundaries_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/sanitation-collection-day-boundary/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
