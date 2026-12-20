# AGENTS.md — 311 Service and Information Requests

Guidance for AI agents and LLMs working with this collection.

## Overview

Philly311 publishes "all service and information requests since December 8th, 2014 submitted to Philly311 via the 311 mobile application, calls, walk-ins, emails, the 311 website or social media."

## Accessing the data

The rows are split into one GeoParquet file per year of `requested_datetime`, at
`year=<YYYY>/service_requests_311.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/service_requests_311/year=2025/service_requests_311.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/environment/service_requests_311/year=*/service_requests_311.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `requested_datetime`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `service_request_id` — the Philly311 request number. It is unique.
- `requested_datetime` — when the request came in. It sets the year file.
- `updated_datetime` — the last change to the request. The refresh uses it to find changed years.
- `expected_datetime`, `closed_datetime` — the target date and the close date. Both are null on open requests, and `expected_datetime` is null on many closed ones.
- `status` — `Open` or `Closed`. `status_notes` — a short outcome, such as `Question Answered`.
- `service_name` — the request type, such as `Information Request` or `Illegal Dumping`. `service_type` is a finer type. `service_code` is a code such as `SR-ST02`, and it is null on some rows.
- `agency_responsible` — the department, such as `Streets Department`. `service_notice` — the promised time, such as `5 Business Days`.
- `address`, `zipcode` — as the requester gave them. Some values are placeholders, such as `.`, `-` or `Philadelphia`, and some ZIP codes are outside Philadelphia.
- `lat`, `lon` — the point. The geometry holds the same point. `media_url` — a photo link, on few rows.
- `subject`, `gdb_geomattr_data` — null on every 2025 row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

The City's table has no requests from 6 December 2014 to 9 January 2016. The 2014 file holds only some of that year. Its rows grow fewer each month, and none was last updated before 2016. The OpenDataPhilly page says the data covers "all service and information requests since December 8th, 2014". Its 2015 download returns no rows. The mirror cannot fill the gap.

A year file holds one calendar year in UTC, not in Philadelphia time. So the 2025 file starts with rows from the evening of 31 December 2024, local time. Filter on the timestamp column itself when the local day matters.

More than half of the 2025 rows have no location, most of them information requests.
They stay in the files with a null geometry. Five points sit far outside the city, one
near El Paso, TX. The refresh empties geometries outside Philadelphia and keeps
`lat` and `lon` as published.

The files start in 2014, and the City's table holds no row dated 2015. So there is no
`year=2015` file. This is a gap in the source.

## Example queries

Requests per year and type, from 2020, through S3:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, service_name, count(*) AS requests
FROM read_parquet('s3://opendataphilly/odp-portolan/environment/service_requests_311/year=*/service_requests_311.parquet', hive_partitioning = true)
WHERE year >= 2020
GROUP BY 1, 2 ORDER BY 1, 3 DESC;
```

Median days to close per department, for requests made in 2025:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT agency_responsible,
       count(*) AS closed,
       median(date_diff('day', requested_datetime, closed_datetime)) AS median_days
FROM read_parquet(getvariable('base') || '/environment/service_requests_311/year=2025/service_requests_311.parquet')
WHERE status = 'Closed'
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `service_requests_311-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is daily ([source](https://opendataphilly.org/datasets/311-service-and-information-requests/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
