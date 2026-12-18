# AGENTS.md — Traffic Preventative Maintenance Districts (boundary lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer was developed to aid the Traffic Division in planning, organizing, and maintaining traffic flow within the City of Philadelphia. Examples include: the maintenance and placing of stop signs and signals and monitoring street travel direction. This collection mirrors the `Traf_PM_Dist_arc` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/traffic_pm_districts_arc/traffic_pm_districts_arc.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one piece of a traffic district boundary, as in `traffic_districts_arc`. The columns are in lower case here.

- `district` — the district the line belongs to, 1 to 3.
- `border` — `0` or `1`. The source does not define it.
- `seg_id`, `f_name`, `st_code` — the street centerline segment, street name and street code that the line follows. `0` and a blank name mean that the line follows no street.
- `f_source` — a one-letter source code: `S`, `H`, `O`, `R`, or blank. The City does not define the codes.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT f_name, count(*) AS lines
FROM read_parquet(getvariable('base') || '/transportation/traffic_pm_districts_arc/traffic_pm_districts_arc.parquet')
WHERE trim(f_name) <> ''
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`traffic_pm_districts_arc.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/traffic-preventative-maintenance-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
