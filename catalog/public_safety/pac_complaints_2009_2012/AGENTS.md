# AGENTS.md — 2009-2012 Police Advisory Commission Complaints

Guidance for AI agents and LLMs working with this collection.

## Overview

If looking for current information, please use the https://opendataphilly.org/datasets/complaints-against-police/. The datasets below show historical information about Complaints filed with the Police Advisory Commission, when it was in operation, against Philadelphia Police officers.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/pac_complaints_2009_2012/pac_complaints_2009_2012.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one complaint to the Police Advisory Commission, from 2009 to 2012.

- `DATE_` — the complaint date.
- `TYPE` — such as `ABUSE OF AUTHORITY`, `PHYSICAL ABUSE` or `VERBAL ABUSE`.
- `UNIT` — the police unit, such as `District 12`.
- `ACTION` — such as `ACCEPT`, `REJECT` or `AUDIT`.
- `STATUS` — such as `Closed` or `Open`. Case varies.
- `AGE`, `RACE`, `SEX` — the complainant. A single space marks an unknown value, and `AGE` is `0` on some rows.
- `LAT`, `LONG_` — the location as numbers.

## Data quality & usage notes

Compare `STATUS` in lower case. The table is a closed archive and does not change.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(DATE_) AS year, TYPE, count(*) AS complaints
FROM read_parquet(getvariable('base') || '/public_safety/pac_complaints_2009_2012/pac_complaints_2009_2012.parquet')
GROUP BY 1, 2 ORDER BY 1, 3 DESC;
```

## Versions

`pac_complaints_2009_2012.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is never ([source](https://opendataphilly.org/datasets/2009-2012-police-advisory-commission-complaints/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
