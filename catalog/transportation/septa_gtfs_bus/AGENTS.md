# AGENTS.md — SEPTA GTFS (bus, trolley and Metro)

Guidance for AI agents and LLMs working with this collection.

## Overview

SEPTA schedule and location information in GTFS format for bus, trolley and subway service. This is the bus feed of SEPTA's current production GTFS release.

This is a [GTFS](https://gtfs.org/documentation/schedule/reference/) feed. Each file of
the feed is one table. `collection.json` lists the tables as the assets
`septa_gtfs_bus-<table>`, each with its row count and columns.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/transportation/septa_gtfs_bus/routes.parquet') LIMIT 5;
```

`stops` and `shapes` have a `geometry` column of points in longitude and latitude
(CRS84). They keep their latitude and longitude columns.

## Joins

The [GTFS reference](https://gtfs.org/documentation/schedule/reference/) defines these keys:

| From | To | Key |
|---|---|---|
| `routes` | `agency` | `agency_id` |
| `trips` | `routes` | `route_id` |
| `trips` | `calendar`, `calendar_dates` | `service_id` |
| `trips` | `shapes` | `shape_id` |
| `stop_times` | `trips` | `trip_id` |
| `stop_times` | `stops` | `stop_id` |
| `stops` | `stops` | `parent_station` to `stop_id` |

A join is valid only inside one release. Do not join a current table to an
archived one: the feed reuses and changes IDs from one release to the next.

## Schema & field notes

The [GTFS reference](https://gtfs.org/documentation/schedule/reference/) defines
every standard table and column. `table:columns` on each asset in
`collection.json` lists the columns of that table. The notes below are
measured from the current release.

- Each file of the feed is one table, at `<table>.parquet`. The conversion keeps
  every column as text unless every value of the column parses as a number.
  So the IDs stay text.
- Dates, such as `start_date` in `calendar` and `feed_end_date` in `feed_info`,
  are `YYYYMMDD` text. Times in `stop_times` are `HH:MM:SS` text.
- Times after midnight continue past `24:00:00`, such as `27:53:56`, as the
  GTFS reference allows. Do not cast them to a time type.
- `routes.route_type` holds `0`, `1`, `3` and `11`. The GTFS reference gives the codes:
  `0` tram or light rail, `1` subway or metro, `2` rail, `3` bus, and `11`
  trolleybus.
- `stops` and `shapes` also have a `geometry` column of points.
- `directions`, `lines` and `route_stops` are not tables of the GTFS reference.
  Their columns, measured:
  - `directions` — `route_id`, `direction_id`, a `direction` name such as
    `Eastbound`, and a `direction_destination`.
  - `route_stops` — the stops of each `route_id` and `direction_id` in order,
    with `route_stop_sort_order` as text.
  - `lines` — a grouping of routes for display, with names, colors and a
    URL, such as `L` for the Market-Frankford Line.
- The feed holds the Metro lines as well as the buses. Routes `L1`, `B1` to
  `B3` and `M1` are route type `1`. The `D`, `G` and `T` trolleys are route type
  `0`. Routes `59`, `66` and `75` are trolleybus routes, type `11`.
- `levels` and `pathways` describe the inside of some stations.

## Data quality & usage notes

- In the current release, every `trips.route_id` is in `routes`, every
  `trips.service_id` is in `calendar` or `calendar_dates`, and every
  `trips.shape_id` is in `shapes`. Every `stop_times.trip_id` and
  `stop_times.stop_id` is in `trips` and `stops`.
- `feed_info` gives the dates the release covers, in `feed_start_date` and
  `feed_end_date`.
- The PMTiles draw one line for each `shape_id`.

## Example queries

The dates this release covers:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/transportation';

SELECT feed_version, feed_start_date, feed_end_date
FROM read_parquet(getvariable('base') || '/septa_gtfs_bus/feed_info.parquet');
```

Trips per route:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/transportation';

SELECT r.route_short_name, r.route_long_name, count(*) AS trips
FROM read_parquet(getvariable('base') || '/septa_gtfs_bus/trips.parquet') t
JOIN read_parquet(getvariable('base') || '/septa_gtfs_bus/routes.parquet') r USING (route_id)
GROUP BY 1, 2 ORDER BY 3 DESC;
```

The stops of route `L1` eastbound, in order:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/transportation';

SELECT rs.route_stop_sort_order::INTEGER AS n, s.stop_name
FROM read_parquet(getvariable('base') || '/septa_gtfs_bus/route_stops.parquet') rs
JOIN read_parquet(getvariable('base') || '/septa_gtfs_bus/stops.parquet') s USING (stop_id)
WHERE rs.route_id = 'L1' AND rs.direction_id = 0
ORDER BY 1;
```

## Versions

The current release is at `<table>.parquet`. Each earlier release stays, every table
and the feed zip together, at `versions/<version>/<table>.parquet` and never changes.
The catalog checks the feed daily and records a new version only when a file of
the feed changed. See "Versions" in the [catalog guide](../../AGENTS.md).
