# AGENTS.md — Streets Dept Code Violation Notices

Guidance for AI agents and LLMs working with this collection.

## Overview

A code violation notice is issued from the Streets Department when a person has violated one or more codes in the City of Philadelphia or violated one or more Streets Department rules and regulations. Addresses have been generalized to the hundred-block level. The dataset does not include all notices, because some are issued as paper tickets.

## Accessing the data

The rows are split into one GeoParquet file per year of `date_added`, at
`year=<YYYY>/streets_code_violation_notices.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=2025/streets_code_violation_notices.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/environment/streets_code_violation_notices/year=*/streets_code_violation_notices.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `date_added`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `date_added` — the date of the notice. It sets the year file.
- `ticket_number` — the notice. It is unique on every 2025 row.
- `violation_code`, `violation_description` — the code section and its text, such as `107141` with `Premises not litter free`. `violation_type` — null on every 2025 row.
- `fine_amount` — `0`, `50`, `75`, `150` or `300` dollars in 2025. The City metadata catalog gives a maximum of $300.
- `warning`, `voided`, `issued`, `property_based` — `0` or `1`. `evidence_found` — `0` on every 2025 row.
- `comments` — the inspector's text.
- `st_name`, `l_hundred`, `r_hundred` — the hundred block. `seg_id` — the street segment. Every 2025 `seg_id` matches a `seg_id` in `street_centerline`.
- `gdb_geomattr_data` — null on every row. `cartodb_id`, `objectid` — row ids from the Carto table.

## Data quality & usage notes

The OpenDataPhilly page says the data does not include every notice, because some are paper tickets. The year files run from 2010. The `year=2010` file also holds the few notices dated 2009. Filter on `date_added` to separate them.

The location is the hundred block, not the property.

## Example queries

Notices and fines per violation in 2025, without voided notices:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT violation_description, count(*) AS notices, sum(fine_amount) AS fines
FROM read_parquet(getvariable('base') || '/environment/streets_code_violation_notices/year=2025/streets_code_violation_notices.parquet')
WHERE voided = 0
GROUP BY 1 ORDER BY 2 DESC
LIMIT 15;
```

The 2025 notices per street segment, with the street name from the centerline:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT n.seg_id, any_value(s.stname) AS street, count(*) AS notices
FROM read_parquet(getvariable('base') || '/environment/streets_code_violation_notices/year=2025/streets_code_violation_notices.parquet') n
JOIN read_parquet(getvariable('base') || '/transportation/street_centerline/street_centerline.parquet') s USING (seg_id)
GROUP BY 1 ORDER BY 3 DESC
LIMIT 20;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `streets_code_violation_notices-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/streets-code-violation-notices/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
