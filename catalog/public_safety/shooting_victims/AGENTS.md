# AGENTS.md — Shooting Victims

Guidance for AI agents and LLMs working with this collection.

## Overview

The Philadelphia Police Department publishes "City-wide shooting victims, including Police Officer-involved shootings".

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/shooting_victims/shooting_victims.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `date_`, `time` — when the shooting happened. `time` is null on a few rows.
- `year` — text. It equals the year of `date_` on all but one row, which reads `2006`.
- `dc_key` — the police incident number. One incident can have several victims, so a value can repeat.
- `dist` — the police district.
- `race` (`B`, `W`, `A`, `U`), `sex` (`M`, `F`), `latino` (`0` or `1`), `age` — the victim.
- `wound` — free text, such as `Multiple`, `Leg` or `Head`. The spelling and case vary.
- `fatal`, `inside`, `outside` — `0` or `1`. `officer_involved`, `offender_injured`, `offender_deceased` — `Y` or `N`, with a space on a few rows.
- `code` — a numeric offense code with no published definition.
- `location` — the block, such as `3400 BLOCK N BROAD ST`. Some rows read `withheld`.
- `point_x`, `point_y` — the point in longitude and latitude. The geometry holds the same point.
- `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

`location` names a block, not an address.

A few rows have no geometry. The officer-involved rows have no `race`, `latino`, `fatal`, `inside` or `outside` values.

The earliest `date_` is in 2015.

## Example queries

Victims and fatal shootings per year:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(date_) AS year, count(*) AS victims, count(*) FILTER (WHERE fatal = '1') AS fatal
FROM read_parquet(getvariable('base') || '/public_safety/shooting_victims/shooting_victims.parquet')
GROUP BY 1 ORDER BY 1;
```

Victims per council district, from the geometry:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT d.district, count(*) AS victims
FROM read_parquet(getvariable('base') || '/public_safety/shooting_victims/shooting_victims.parquet') s
JOIN read_parquet(getvariable('base') || '/boundaries/council_districts_2024/council_districts_2024.parquet') d
  ON ST_Intersects(s.geometry, d.geometry)
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`shooting_victims.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/shooting-victims/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
