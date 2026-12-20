# AGENTS.md — Philadelphia Free Food and Meal Sites

Guidance for AI agents and LLMs working with this collection.

## Overview

The City of Philadelphia Office of Children and Families (OCF) partners with local food banks to find locations in the city for meal sites. The food banks provide information such as address, hours of operation, and eligibility that OCF enters to feed the meal site finder application.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/free_meal_sites/free_meal_sites.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `site_name` — such as `Bethesda Project`, `Lutheran Settlement House` or `Allegheny West Foundation`.
- `address` — such as `1340 Frankford Ave`, `10100 Jamison Ave.` or `169 W. Wyoming Ave.`.
- `phone_number` — such as `215-985-1600`, `southphlcommunityfridge@gmail.com` or `856-209-3819`. Null on some rows.
- `category` — such as `PHILABUNDANCE`, `Caring for Friends Food Site` or `SHARE FOOD PROGRAM`.
- `zip_code` — such as `19144`, `19104` or `19143`. Null on some rows.
- `category_type` — such as `Food Site`, `General Meal Site` or `Senior Meal Site`. `Food Site` is most rows.
- `site_key` — unique on every row, such as `1`. Null on most rows.
- `status` — one of `Active` or `Permanently Closed`. `Active` is most rows.
- `website` — such as `https://www.philabundance.org/`, `https://www.sharefoodprogram.org/` or `https://caringforfriends.org/`. Null on some rows.
- `x` — from `-75.2518` to `-74.9755`. Null on some rows.
- `y` — from `39.8977` to `40.1229`. Null on some rows.
- `hours_mon_start1` — such as `09:00`, `10:00` or `12:00`. Null on most rows.
- `hours_mon_end1` — such as `13:00`, `12:00` or `17:00`. Null on most rows.
- `hours_mon_start2` — one of `12:00`, `14:00` or `17:00`. `12:00` is most rows. Null on most rows.
- `hours_mon_end2` — one of `13:00` or `18:00`. `13:00` is most rows. Null on most rows.
- `hours_mon_exceptions` — such as `Dinner is also available from 5-6 PM` or `Open Mondays for seniors only`. Null on most rows.
- `hours_tues_start1` — such as `09:00`, `10:00` or `11:00`. Null on most rows.
- `hours_tues_end1` — such as `13:00`, `12:00` or `15:00`. Null on most rows.
- `hours_tues_start2` — such as `12:00`, `13:00` or `15:00`. Null on most rows.
- `hours_tues_end2` — such as `13:00`, `15:00` or `18:00`. Null on most rows.
- `hours_tues_exceptions` — such as `Open on the second Tuesday of the month`. Null on most rows.
- `hours_wed_start1` — such as `09:00`, `12:00` or `10:00`. Null on most rows.
- `hours_wed_end1` — such as `13:00`, `12:00` or `14:00`. Null on most rows.
- `hours_wed_start2` — such as `12:00`, `16:00` or `16:30`. Null on most rows.
- `hours_wed_end2` — one of `18:00`, `13:00` or `<Null>`. Null on most rows.
- `hours_wed_exceptions` — such as `Open on the third Wednesday of the month`. Null on most rows.
- `hours_thurs_start1` — such as `10:00`, `09:00` or `11:00`. Null on most rows.
- `hours_thurs_end1` — such as `12:00`, `13:00` or `17:00`. Null on most rows.
- `hours_thurs_start2` — such as `12:00`, `<Null>` or `16:30`. Null on most rows.
- `hours_thurs_end2` — one of `13:00` or `18:00`. `13:00` is most rows. Null on most rows.
- `hours_thurs_exceptions` — such as `<Null>` or `Dinner is also available from 5-6 PM`. Null on most rows.
- `hours_fri_start1` — such as `09:00`, `10:00` or `11:00`. Null on most rows.
- `hours_fri_end1` — such as `12:00`, `13:00` or `17:00`. Null on most rows.
- `hours_fri_start2` — one of `12:00` or `17:00`. `12:00` is most rows. Null on most rows.
- `hours_fri_end2` — one of `13:00` or `18:00`. `13:00` is most rows. Null on most rows.
- `hours_fri_exceptions` — such as `Open on the first Friday of the month` or `Dinner is also available from 5-6 PM`. Null on most rows.
- `hours_sat_start1` — such as `10:00`, `11:00` or `12:00`. Null on most rows.
- `hours_sat_end1` — such as `13:00`, `12:00` or `11:00`. Null on most rows.
- `hours_sat_start2` — unique on every row, such as `11:00`. Null on most rows.
- `hours_sat_end2` — unique on every row, such as `12:00`. Null on most rows.
- `hours_sat_exceptions` — such as `Open on the third Saturday of the month`. Null on most rows.
- `hours_sun_start1` — such as `12:00`, `13:30` or `09:00`. Null on most rows.
- `hours_sun_end1` — such as `13:00`, `18:00` or `12:00`. Null on most rows.
- `hours_sun_start2` — unique on every row, such as `12:00`. Null on most rows.
- `hours_sun_end2` — unique on every row, such as `13:00`. Null on most rows.
- `hours_sun_exceptions` — unique on every row, such as `Dinner is also available from 5-6 PM`. Null on most rows.
- `email` — unique on every row, such as `mraha@philabundance.org`. Null on most rows.
- `seasonally_closed` — one of `<Null>` or `yes`. `<Null>` is most rows. Null on most rows.
- `zip_code_exceptions` — such as `19114, 19115, 19116, 19136, 19152, 19154`. Null on most rows.
- `hours_mon_start3` — `17:00` on every row that has a value. Null on most rows.
- `hours_mon_end3` — `18:00` on every row that has a value. Null on most rows.
- `hours_thurs_start3` — `17:00` on every row that has a value. Null on most rows.
- `hours_thurs_end3` — `18:00` on every row that has a value. Null on most rows.
- `hours_fri_start3` — `17:00` on every row that has a value. Null on most rows.
- `hours_fri_end3` — `18:00` on every row that has a value. Null on most rows.
- `hours_sat_start3` — `17:00` on every row that has a value. Null on most rows.
- `hours_sat_end3` — `18:00` on every row that has a value. Null on most rows.
- `hours_sun_start3` — `17:00` on every row that has a value. Null on most rows.
- `hours_sun_end3` — `18:00` on every row that has a value. Null on most rows.
- `temporary_closure`, `hours_tues_start3`, `hours_tues_end3`, `hours_wed_start3`, `hours_wed_end3` — null on every row.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

`phone_number` holds an email address on a few rows. The `hours_*` columns are text such as `09:00`.

## Example queries

Rows per `category_type`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "category_type", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/free_meal_sites/free_meal_sites.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/free_meal_sites/free_meal_sites.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`free_meal_sites.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/free-food-and-meal-sites/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
