# AGENTS.md — Crime Incidents

Guidance for AI agents and LLMs working with this collection.

## Overview

The Philadelphia Police Department publishes "Crime incidents from the Philadelphia Police Department. Part I crimes include violent offenses such as aggravated assault, rape, arson, among others. Part II crimes include simple assault, prostitution, gambling, fraud, and other non-violent offenses."

## Accessing the data

The rows are split into one GeoParquet file per year of `dispatch_date_time`, at
`year=<YYYY>/crime_incidents.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/crime_incidents/year=2025/crime_incidents.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/public_safety/crime_incidents/year=*/crime_incidents.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `dispatch_date_time`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `dispatch_date_time` — when the police dispatched the call, with time zone. It sets the year file.
- `dispatch_date`, `dispatch_time` — the same moment as text. `hour` — the hour as an integer.
- `dc_key` — the police incident number, stored as a double. Cast it to `BIGINT` before you compare it with another table.
- `dc_dist` — the police district as two-digit text, such as `09`. `psa` — the police service area as text, `1` to `5` or `A`. It is null on a few rows.
- `ucr_general` — the Uniform Crime Reporting code as text, in hundreds, such as `600`. `text_general_code` — its name, such as `Thefts` or `Other Assaults`.
- `location_block` — the block, such as `5500 BLOCK TULIP ST`, or an intersection. The spelling and case vary.
- `point_x`, `point_y` — the point as the City published it. Most rows hold longitude and latitude, but some 2025 rows hold projected coordinates in the millions. Use `geometry` for maps and joins.
- `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

A year file holds one calendar year in UTC, not in Philadelphia time. So the 2025 file starts with rows from the evening of 31 December 2024, local time. Filter on the timestamp column itself when the local day matters.

Some rows have no geometry. A few 2025 and 2026 rows have a point at 0,0, often at
the airport (`location_block` such as `Pia Baggage Claim F`). Three 2024 rows have a
point near Erie, PA, with a Philadelphia `location_block`. The refresh empties those
geometries and keeps `point_x` and `point_y` as published.
`odp:emptied_geometries` in `collection.json` counts them per year.

The City's table holds one row with no value except its ids. The refresh leaves it out.

A shooting victim's `dc_key` in `shooting_victims` matches a crime `dc_key` for most 2025 victims.

## Example queries

Incidents per year and offense, from 2020, through S3:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, text_general_code, count(*) AS incidents
FROM read_parquet('s3://opendataphilly/odp-portolan/public_safety/crime_incidents/year=*/crime_incidents.parquet', hive_partitioning = true)
WHERE year >= 2020
GROUP BY 1, 2 ORDER BY 1, 3 DESC;
```

The crime incident of each 2025 shooting victim:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT s.dc_key, s.date_, s.fatal, c.text_general_code, c.location_block
FROM read_parquet(getvariable('base') || '/public_safety/shooting_victims/shooting_victims.parquet') s
JOIN read_parquet(getvariable('base') || '/public_safety/crime_incidents/year=2025/crime_incidents.parquet') c
  ON c.dc_key::BIGINT = s.dc_key
WHERE year(s.date_) = 2025
LIMIT 20;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `crime_incidents-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is daily ([source](https://opendataphilly.org/datasets/crime-incidents/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
