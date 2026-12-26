# AGENTS.md — PATCO GTFS

Guidance for AI agents and LLMs working with this collection.

## Overview

The General Transit Feed Specification (GTFS) feed for the PATCO train schedule.

This is a [GTFS](https://gtfs.org/documentation/schedule/reference/) feed. Each file of
the feed is one table. `collection.json` lists the tables as the assets
`patco_gtfs-<table>`, each with its row count and columns.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/transportation/patco_gtfs/routes.parquet') LIMIT 5;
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
- No time in `stop_times` is later than `23:59:00`.
- `routes.route_type` holds `1` on its one route. The GTFS reference gives the codes:
  `0` tram or light rail, `1` subway or metro, `2` rail, `3` bus, and `11`
  trolleybus.
- `stops` and `shapes` also have a `geometry` column of points.
- The fares use `fare_attributes` and `fare_rules`, the older fare tables of
  the GTFS reference.
- `transfers` has no rows.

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
FROM read_parquet(getvariable('base') || '/patco_gtfs/feed_info.parquet');
```

Trips per route:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan/transportation';

SELECT r.route_short_name, r.route_long_name, count(*) AS trips
FROM read_parquet(getvariable('base') || '/patco_gtfs/trips.parquet') t
JOIN read_parquet(getvariable('base') || '/patco_gtfs/routes.parquet') r USING (route_id)
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

The current release is at `<table>.parquet`. Each earlier release stays, every table
and the feed zip together, at `versions/<version>/<table>.parquet` and never changes.
The catalog checks the feed daily and records a new version only when a file of
the feed changed. See "Versions" in the [catalog guide](../../AGENTS.md).
