# AGENTS.md — Licenses and Inspections Complaints

Guidance for AI agents and LLMs working with this collection.

## Overview

Complaints that were entered via 311 or by an individual in the department. Each row in the table represents a single call. Calls are sometimes bunched into one complaint, all sharing the same unique number.

## Accessing the data

The rows are split into one GeoParquet file per year of `complaintdate`, at
`year=<YYYY>/li_complaints.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_complaints/year=2025/li_complaints.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/land_use_zoning/li_complaints/year=*/li_complaints.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `complaintdate`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `complaintdate` — the date the complaint came in. It sets the year file. It is a date at local midnight.
- `complaintnumber` — the complaint, such as `CM-2025-012825`. It is unique on every 2025 row. The City metadata catalog says it was `SERVNO` in the earlier data.
- `complaintcode`, `complaintcodename` — the complaint type, such as `PME` with `PROPERTY MAINTENANCE COMPLAINT` or `VL` with `VACANT LOT`.
- `unitresponsible` — the L&I unit, such as `QOL PM EXTERIOR INVESTIGATOR`.
- `complaintstatus` — such as `CLOSED` or `UNDER INVESTIGATION`. `complaintresolution_date` — null while the complaint is open.
- `casenumber`, `casestatus`, `posse_jobid` — the case that the complaint opened. They are null when no case was opened.
- `initialinvestigation_date` — the first completed investigation. It can be in a later year than the complaint.
- `ticket_num_311` — the 311 ticket. It is null on some rows.
- `opa_account_num`, `opa_owner` — the OPA account and owner. `address`, `unit_type`, `unit_num`, `zip`, `addressobjectid`, `parcel_id_num`, `censustract`, `council_district` — the place, as in `li_case_investigations`.
- `geocode_x`, `geocode_y` — projected coordinates, not longitude and latitude. Use `geometry` for maps and joins.
- `systemofrecord` — `ECLIPSE` on every 2025 row. `gdb_geomattr_data` — null on every row.

## Data quality & usage notes

The year files run from 2007. The `year=2006` file holds every complaint dated 2006 or earlier. There are only a few, and their dates are doubtful. Filter on `complaintdate` to separate them.

Each row is one call. Several calls can share one case. Of the 2025 case numbers in this file, about half appear in the 2025 file of `li_case_investigations`. That file holds the investigations completed in 2025, so a case investigated in another year does not match.

## Example queries

Complaints per type in 2025:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT complaintcodename, count(*) AS complaints
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_complaints/year=2025/li_complaints.parquet')
GROUP BY 1 ORDER BY 2 DESC
LIMIT 15;
```

The 2025 complaints per council district and status:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT council_district, complaintstatus, count(*) AS complaints
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_complaints/year=2025/li_complaints.parquet')
GROUP BY 1, 2 ORDER BY 1, 3 DESC;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `li_complaints-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-complaints/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
