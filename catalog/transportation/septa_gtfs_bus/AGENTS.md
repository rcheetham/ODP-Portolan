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

## Versions

The current release is at `<table>.parquet`. Each earlier release stays, every table
and the feed zip together, at `versions/<version>/<table>.parquet` and never changes.
The catalog checks the feed daily and records a new version only when a file of
the feed changed. See "Versions" in the [catalog guide](../../AGENTS.md).
