# AGENTS.md — Licenses and Inspections: Case Investigations

Guidance for AI agents and LLMs working with this collection.

## Overview

All investigations completed on a property with property maintenance violations by an inspector of the Department of Licenses & Inspections.

## Accessing the data

The rows are split into one GeoParquet file per year of `investigationcompleted`, at
`year=<YYYY>/li_case_investigations.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=2025/li_case_investigations.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/land_use_zoning/li_case_investigations/year=*/li_case_investigations.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `investigationcompleted`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `investigationcompleted` — the date the investigation was completed. It sets the year file.
- `investigationprocessid` — the investigation. It is unique on every 2025 row.
- `casenumber` — the case, such as `CF-2025-095185`. One case holds several investigations. `posse_jobid` is the case's job id.
- `casetype` — such as `NOTICE OF VIOLATION` or `SITE VIOLATION NOTICE`. `casepriority` — such as `STANDARD` or `UNSAFE`. `caseresponsibility` — the unit, such as `CLIP` or `CSU INVESTIGATOR`.
- `investigationstatus` — `FAILED` or `PASSED`. Most 2025 investigations failed. A few rows are null.
- `investigationtype` — null on every 2025 row, although the City metadata catalog defines it as the type of investigation.
- `opa_account_num` — the OPA account. It joins to `parcel_number` in `opa_properties_public`. `opa_owner` — the owner, as OPA records it.
- `address`, `unit_type`, `unit_num`, `zip` — the address. `zip` has five or nine digits. `addressobjectid`, `parcel_id_num` — City address and PWD parcel ids. `censustract` — six-digit text.
- `geocode_x`, `geocode_y` — projected coordinates, not longitude and latitude. Use `geometry` for maps and joins.
- `council_district` — null on every 2025 row.
- `systemofrecord` — `ECLIPSE` on every 2025 row. The City metadata catalog says ECLIPSE holds records from March 2020 and HANSEN the records before.
- `gdb_geomattr_data` — null on every row. `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

A year file holds one calendar year in UTC, not in Philadelphia time. Filter on `investigationcompleted` itself when the local day matters.

The `year=2001` file holds every investigation completed in 2001 or earlier, one of them dated 1933. There are few rows, and their dates are doubtful. The 2002 file is a partial year. Filter on `investigationcompleted` to separate the years.

For 2025, nearly every row with an `opa_account_num` matches a `parcel_number` in `opa_properties_public`. A few rows have no address, and they have no geometry.

## Example queries

Investigations per case priority and result in 2025:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT casepriority, investigationstatus, count(*) AS investigations
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_case_investigations/year=2025/li_case_investigations.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC;
```

The 2025 failed investigations per OPA owner:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT opa_owner, count(*) AS failed
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_case_investigations/year=2025/li_case_investigations.parquet')
WHERE investigationstatus = 'FAILED' AND opa_owner IS NOT NULL
GROUP BY 1 ORDER BY 2 DESC
LIMIT 20;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `li_case_investigations-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-case-investigations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
