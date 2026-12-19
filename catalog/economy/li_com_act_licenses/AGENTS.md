# AGENTS.md — Licenses and Inspections Commercial Activity Licenses

Guidance for AI agents and LLMs working with this collection.

## Overview

Commercial Activity Licenses are required by entities doing business in the City of Philadelphia. Information includes license number, application date, issuance date, applicant information, business entity name and other related information.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/li_com_act_licenses/li_com_act_licenses.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `licensenum` — the license. It is unique on every row.
- `licensetype` — `Activity` on every row. `revenuecode` — `3702` on every row.
- `licensestatus` — `Active`, `Closed`, `Inactive` or `Revoked`. Nearly every license is active.
- `issuedate` — from 1989 on. One issue date in 2005 holds far more rows than any other.
- `companyname` — the license holder. `legalentitytype` — `Individual` or `Company`. `legalfirstname`, `legallastname` — null for about half the rows.
- `legalentityid` — the legal entity. `li_trade_licenses` joins on it.
- `ownercontact1name` to `ownercontact2zippostalcode` — up to two owner contacts. They are null on most rows. The state is a two-letter value with only the first letter in capitals, such as `Pe` and `Ne`. The city has many spellings, such as `Philadelphia` and `PHILADELPHIA`.
- `posse_jobid`, `objectid`, `cartodb_id` — internal ids. `the_geom`, `the_geom_webmercator` — empty text columns from the Carto table.

## Data quality & usage notes

The table has no geometry and no business address. It names people. A license stays `Active` for years, so the count of active licenses is not a count of open businesses.

## Example queries

Licenses issued per year, by entity type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT year(issuedate) AS year, legalentitytype, count(*) AS licenses
FROM read_parquet(getvariable('base') || '/economy/li_com_act_licenses/li_com_act_licenses.parquet')
GROUP BY 1, 2 ORDER BY 1 DESC, 2;
```

## Versions

`li_com_act_licenses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-commercial-activity-licenses/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
