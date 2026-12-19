# AGENTS.md — L&I Board Decisions

Guidance for AI agents and LLMs working with this collection.

## Overview

The Department of Licenses and Inspections accepts appeals of violations, refusals, revocations and denials to the Board of Building Standards, the L&I Review Board and the Zoning Board of Adjustment. This collection holds the decisions of the appeal boards (LIRB, ZBA, BBS).

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_board_decisions/li_board_decisions.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `appealnumber` — the appeal. One appeal has several rows, one per decision or hearing. Nearly every row matches an `appealnumber` in `li_appeals`.
- `decision` — the board's decision, such as `CONTINUED`, `GRANTED`, `GRANTED/PROV` or `Granted`. The case differs by system.
- `decisiondate` — the date of the decision, from 2000 to 2023.
- `meetingremarks` — remarks, such as `COMPLIED` or `FOR WANT OF APPEARANCE`. Null on most rows.
- `meetingitemnumber`, `scheduleddate`, `meetingstatus` — the meeting. They are set only on the ECLIPSE rows.
- `systemofrecord` — `HANSEN` or `ECLIPSE`. Most rows are HANSEN.
- `internaljobid` — an internal job id.
- `location`, `council_district`, `posse_jobid` — null on every row.
- `cartodb_id`, `objectid` — row ids from the Carto table.

## Data quality & usage notes

The table has no geometry. Join it to `li_appeals` on `appealnumber` for the place and the board. The decisions end in 2023, although `li_appeals` has later decisions in its own `decision` column.

## Example queries

Decisions per board, with the case of the value normalized:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT a.simplifiedappealtype, upper(b.decision) AS decision, count(*) AS decisions
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_board_decisions/li_board_decisions.parquet') b
JOIN (SELECT DISTINCT appealnumber, simplifiedappealtype
      FROM read_parquet(getvariable('base') || '/land_use_zoning/li_appeals/li_appeals.parquet')) a USING (appealnumber)
GROUP BY 1, 2 ORDER BY 1, 3 DESC;
```

## Versions

`li_board_decisions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-appeals-of-code-violations-and-permit-refusals/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
