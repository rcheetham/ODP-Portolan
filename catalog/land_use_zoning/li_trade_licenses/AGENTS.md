# AGENTS.md — Licenses and Inspections Trade Licenses

Guidance for AI agents and LLMs working with this collection.

## Overview

Information regarding individuals who have applied for trades licenses such as General Contractor, Master Plumber, and more. Information includes the individual's name, license number, license status, issue date, expiration date, company name, and revenue code.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_trade_licenses/li_trade_licenses.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `licensenumber` — the license. It is unique on every row.
- `licensetype` — such as `CONTRACTOR`, `ENGINEER A` or `PLUMBER APPRENTICE`. `revenuecode` — the code for the type. `licensetypeobjectid` — an id for the type.
- `licensestatus` — `INACTIVE`, `ACTIVE`, `CLOSED`, `EXPIRED`, `REVOKED` or `SUSPENDED`. Most licenses are inactive.
- `issuedate` — from 1964 on. One issue date, the first day of 2009, holds far more rows than any other. `expirationdate` — can be years in the future, and is null on some rows.
- `contactname` — the person licensed. `companyname` — null on most rows. It also holds values that are not companies, such as `CERT I,II`, `SMW LOCAL 27` or `APPRENTICE`.
- `icccategory` — the qualifications of a special inspector. It is null on nearly every row.
- `licenseelegalentityid` — the legal entity. Every value matches a `legalentityid` in `li_com_act_licenses`. `commercialactivitylicense` — a Commercial Activity License number.
- `posse_jobid`, `objectid`, `cartodb_id` — internal ids. `the_geom`, `the_geom_webmercator` — empty text columns from the Carto table.

## Data quality & usage notes

The table has no geometry and no address. It names people. Use it to look up a license, not to profile people.

## Example queries

Active licenses per type:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT licensetype, count(*) AS active
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_trade_licenses/li_trade_licenses.parquet')
WHERE licensestatus = 'ACTIVE'
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`li_trade_licenses.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-trade-licenses/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
