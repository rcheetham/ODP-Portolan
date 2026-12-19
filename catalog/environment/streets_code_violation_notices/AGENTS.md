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
on `year` reads only the files of that year. Rows without a `date_added`
have a null `year`.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `streets_code_violation_notices-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/streets-code-violation-notices/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
