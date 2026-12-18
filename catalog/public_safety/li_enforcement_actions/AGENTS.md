# AGENTS.md — L&I Enforcement Actions

Guidance for AI agents and LLMs working with this collection.

## Overview

An enforcement action is L&I’s legally authorized intervention to stop unsafe or unlawful activity, require corrective action, and ensure compliance with city codes through notices, orders, fines, or operational restrictions. This datasets represents enforcement actions of the types listed in the metadata related to L&I cases where an investigation has been completed.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/li_enforcement_actions/li_enforcement_actions.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

One row is one L&I enforcement action. The table has no geometry.

- `enforcementactionnumber`, `jobid` — the action, such as `EF-2026-006969`. Each is unique.
- `casenumber`, `parentjobid` — the case the action belongs to. A case can have more than one action. Almost all case numbers match `casenumber` in `li_violations`.
- `enforcementtype` — such as `CLIP Expo Abatement`, `CLIP Vacant Lot Abatement` or `Unfit - Order to Vacate`.
- `statusdescription` — `Closed`, `Cancelled`, `Issued` or `Non Compliant`.
- `createddate`, `completeddate` — when the action was created and completed.
- `addressobjectid`, `address`, `unit_type`, `unit_num`, `zip` — the location.

## Data quality & usage notes

`li_violations` is split by year. Read the year files that cover the action dates for a join.

## Example queries

Actions by type and status:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT enforcementtype, statusdescription, count(*) AS actions
FROM read_parquet(getvariable('base') || '/public_safety/li_enforcement_actions/li_enforcement_actions.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC LIMIT 10;
```

## Versions

`li_enforcement_actions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-enforcement-actions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
