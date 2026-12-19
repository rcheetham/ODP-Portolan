# AGENTS.md — L&I Court Appeals

Guidance for AI agents and LLMs working with this collection.

## Overview

The Department of Licenses and Inspections accepts appeals of violations, refusals, revocations and denials to the Board of Building Standards, the L&I Review Board and the Zoning Board of Adjustment. This collection holds the appeals that went to court, with the status and results of the court proceedings.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_court_appeals/li_court_appeals.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `appealnumber` — the appeal. It joins to `appealnumber` in `li_appeals`, and nearly every row matches.
- `court` — `CCP` on all rows but one, which is `CWC`. The source does not expand the codes.
- `courtactiondate` — the date of the court action. The dates run from 2007 to February 2020.
- `courtcasenumber` — the court case, as free text in several formats, such as `August Term 2010, No. 00527`.
- `courtaction`, `courtresult` — such as `GRANTED`, `DENIED`, `WITHDRAWN`, `DISMISSED` or `REMAND`. `courtresult` is null on some rows.
- `courtproviso` — conditions, as free text. It is null on most rows.
- `internaljobid` — an internal job id.
- `systemofrecord` — `HANSEN` on every row. So the table holds no court appeals after the move to ECLIPSE in March 2020.
- `the_geom`, `the_geom_webmercator` — empty text columns from the Carto table. `cartodb_id`, `objectid` — row ids from the Carto table.

## Data quality & usage notes

The table has no geometry. Join it to `li_appeals` for the place.

## Example queries

Court appeals per result and the board of the appeal:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT a.simplifiedappealtype, c.courtresult, count(*) AS court_appeals
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_court_appeals/li_court_appeals.parquet') c
JOIN read_parquet(getvariable('base') || '/land_use_zoning/li_appeals/li_appeals.parquet') a USING (appealnumber)
GROUP BY 1, 2 ORDER BY 1, 3 DESC;
```

## Versions

`li_court_appeals.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-appeals-of-code-violations-and-permit-refusals/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
