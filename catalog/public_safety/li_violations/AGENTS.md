# AGENTS.md — L&I Code Violations

Guidance for AI agents and LLMs working with this collection.

## Overview

The Department of Licenses and Inspections publishes "Violations issued by the Department of Licenses and Inspections in reference to the Philadelphia Building Construction and Occupancy Code."

## Accessing the data

The rows are split into one GeoParquet file per year of `violationdate`, at
`year=<YYYY>/li_violations.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_violations/year=2025/li_violations.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/public_safety/li_violations/year=*/li_violations.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `violationdate`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `violationdate` — the date of the violation. It sets the year file.
- `violationnumber` — the violation, such as `VI-2025-038636`. It is unique on nearly every row.
- `casenumber` — the case, such as `CF-2025-027675`. One case holds several violations. `posse_jobid` is the case's job id.
- `casecreateddate`, `casecompleteddate` — the case dates. A case can start years before a violation in it.
- `casetype` — such as `NOTICE OF VIOLATION`. `casestatus` — such as `CLOSED` or `IN VIOLATION`. `caseprioritydesc` — such as `STANDARD`, `UNSAFE` or `IMMINENTLY DANGEROUS`. `caseresponsibility` — the unit, such as `CLIP`.
- `violationcode`, `violationcodetitle` — the code section and its title, such as `PM15-302.4` and `EXTERIOR AREA WEEDS`. Some titles end in a newline.
- `violationstatus` — such as `COMPLIED` or `OPEN`. `violationresolutiondate`, `violationresolutioncode` — null while the violation is open.
- `mostrecentinvestigation` — the last inspection. The refresh uses it to find changed years.
- `opa_account_num` — the OPA account. It joins to `parcel_number` in `opa_properties_public`. `opa_owner` — the owner, as OPA records it.
- `address`, `unit_type`, `unit_num`, `zip` — the address. `zip` has five or nine digits.
- `addressobjectid`, `parcel_id_num` — City address and parcel ids. `censustract` — six-digit text. `council_district` — text.
- `geocode_x`, `geocode_y` — projected coordinates, not longitude and latitude. Use `geometry` for maps and joins.
- `publicnov` — a link to the notice. `underappeal` — `Y` or `N`. `systemofrecord` — `ECLIPSE` on every 2025 row.
- `gdb_geomattr_data` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

A year file holds one calendar year in UTC, not in Philadelphia time. So the 2025 file starts with rows from the evening of 31 December 2024, local time. Filter on the timestamp column itself when the local day matters.

A few rows have no address, and they have no geometry. For 2025, nearly every row
with an `opa_account_num` matches a `parcel_number` in `opa_properties_public`.

## Example queries

Violations per year and priority, from 2020, through S3:

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, caseprioritydesc, count(*) AS violations
FROM read_parquet('s3://opendataphilly/odp-portolan/public_safety/li_violations/year=*/li_violations.parquet', hive_partitioning = true)
WHERE year >= 2020
GROUP BY 1, 2 ORDER BY 1, 3 DESC;
```

Open 2025 violations per council district and code title:

```sql
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT council_district, violationcodetitle, count(*) AS open_violations
FROM read_parquet(getvariable('base') || '/public_safety/li_violations/year=2025/li_violations.parquet')
WHERE violationstatus = 'OPEN'
GROUP BY 1, 2 ORDER BY 3 DESC
LIMIT 20;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `li_violations-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is daily ([source](https://opendataphilly.org/datasets/licenses-and-inspections-code-violations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
