# AGENTS.md — Licenses and Inspections Dumpsters

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset contains tabular data about dumpsters that are serviced by a licensed business. Dumpsters in this dataset can be joined to dumpster business licenses to obtain the approximate locations of dumpsters.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_dumpsters/li_dumpsters.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The table has no geometry.

- `medallionid` — the dumpster medallion. Some rows are null, blank or a placeholder such as `temp222`, and a few medallions repeat.
- `dumpstertype` — `Trash` or `Recycle`.
- `dumpstersize` — `Greater than or equal to 1 cu. yd.` or `Less than 1 cubic yard`.
- `ishistoric` — `Y` or `N`.
- `createddate` — when the record was made. Many records share timestamps from the 2010 data load.
- `lastupdateddate` — the last edit.
- `licenseid` — the business license of the dumpster's holder. It matches `posse_jobid` in `li_business_licenses` for almost every ID.

## Data quality & usage notes

- `lastupdateddate` is `1899-12-31 19:00` Eastern on most rows. That is an empty date from the source system, not a real edit. Treat it as null.
- Join to `li_business_licenses` to place a dumpster. Cast `licenseid` to text, because `posse_jobid` is text there.

## Example queries

Dumpsters for each license type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT b.licensetype, count(*) AS dumpsters
FROM read_parquet(getvariable('base') || '/economy/li_dumpsters/li_dumpsters.parquet') d
JOIN read_parquet(getvariable('base') || '/economy/li_business_licenses/li_business_licenses.parquet') b
  ON b.posse_jobid = d.licenseid::varchar
GROUP BY 1 ORDER BY 2 DESC LIMIT 5;
```

## Versions

`li_dumpsters.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-dumpsters/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
