# AGENTS.md — L&I Building and Zoning Permits

Guidance for AI agents and LLMs working with this collection.

## Overview

The Department of Licenses and Inspections publishes building and zoning permits. "Zoning permits are issued to authorize new construction or additions to a building or to authorize the change of use in a building or ground. Building permits are required before the start of a specific construction activity to enlarge, repair, change, add to or demolish a structure, and to install equipment or systems in a structure."

## Accessing the data

The rows are split into one GeoParquet file per year of `permitissuedate`, at
`year=<YYYY>/li_permits.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_permits/year=2025/li_permits.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/land_use_zoning/li_permits/year=*/li_permits.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `permitissuedate`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `permitissuedate` — when L&I issued the permit. It sets the year file.
- `permitnumber` — the permit, such as `ZP-2025-011189`. It is unique. `posse_jobid` is unique too. `parentjobid` — the job that a permit belongs to, on some rows.
- `permittype`, `permitdescription` — the kind, such as `Plumbing` and `Plumbing Permit`.
- `typeofwork` — such as `New Construction`. Similar values have different spellings, such as `Addition and/or Alteration` and `Addition and/or Alterations`.
- `approvedscopeofwork` — free text, with line breaks and tabs.
- `status` — such as `Completed`, `Issued` or `Expired`. `permitcompleteddate` — null on permits not complete.
- `commercialorresidential` — `Commercial` or `Residential`. `applicanttype` — such as `Professional / Tradesperson`.
- `contractorname` — the contractor. `contractoraddress1` holds the name and the full address on several lines. `contractoraddress2`, `contractorcity`, `contractorstate`, `contractorzip` are null on every 2025 row.
- `mostrecentinsp` — the last inspection. The refresh uses it to find changed years.
- `usecategories`, `occupancytype`, `typeofstructure`, `numberofunits`, `numberofstories`, `areaofdisturbance` — building facts, null on most rows. `numberofstories` has implausible values, such as `21000`.
- `certificateofoccupancyrequired`, `certificateofoccupancydate`, `certificateofoccupancylink`, `denialdate`, `denialdocumentlink`, `zoningpermitjobid` — on few rows.
- `opa_account_num` — the OPA account. It joins to `parcel_number` in `opa_properties_public`. `opa_owner` — the owner, as OPA records it.
- `address`, `unit_type`, `unit_num`, `zip` — the address. `addressobjectid`, `parcel_id_num` — City ids. `censustract` — six-digit text. `council_district` — text.
- `geocode_x`, `geocode_y` — projected coordinates, not longitude and latitude. Use `geometry` for maps and joins.
- `systemofrecord` — `ECLIPSE` on every 2025 row. `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

A year file holds one calendar year in UTC, not in Philadelphia time. So the 2025 file starts with rows from the evening of 31 December 2024, local time. Filter on the timestamp column itself when the local day matters.

Permits with no `permitissuedate` are in the no-date file. Some 2025 permits have a
`permitcompleteddate` years before `permitissuedate`. For 2025, nearly every row
with an `opa_account_num` matches a `parcel_number` in `opa_properties_public`.

## Example queries

New construction permits per year, from 2015, through S3:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, commercialorresidential, count(*) AS permits
FROM read_parquet('s3://opendataphilly/odp-portolan/land_use_zoning/li_permits/year=*/li_permits.parquet', hive_partitioning = true)
WHERE year >= 2015 AND typeofwork ILIKE 'New Construction%'
GROUP BY 1, 2 ORDER BY 1, 2;
```

2025 permits with the property's OPA category:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT o.category_code_description, p.permittype, count(*) AS permits
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_permits/year=2025/li_permits.parquet') p
JOIN read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o
  ON o.parcel_number = p.opa_account_num
GROUP BY 1, 2 ORDER BY 3 DESC
LIMIT 20;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `li_permits-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is daily ([source](https://opendataphilly.org/datasets/licenses-and-inspections-building-and-zoning-permits/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
