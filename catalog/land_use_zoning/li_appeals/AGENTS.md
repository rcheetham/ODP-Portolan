# AGENTS.md — L&I Appeals

Guidance for AI agents and LLMs working with this collection.

## Overview

The Department of Licenses and Inspections accepts appeals of violations, refusals, revocations and denials to the Board of Building Standards, the L&I Review Board and the Zoning Board of Adjustment. This collection holds the appeals.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_appeals/li_appeals.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `appealnumber` — the appeal. It is unique on nearly every row. Older numbers are plain digits and newer ones read `HA-2023-003615`.
- `simplifiedappealtype` — the board: `ZBA` (Zoning Board of Adjustment), `LIRB` (L&I Review Board), `BBS` (Board of Building Standards), and a few others. `appealtype` — the precise type, such as `ZBA Permit Denial - Variance`. It is null on the HANSEN rows.
- `applicationtype` — the system type, such as `RB_ZBA` or `Zoning Board of Adjustment`. The two systems spell it differently.
- `appealstatus` — such as `CLOSED`, `OPEN`, `Closed` or `Completed`. The case differs by system.
- `decision`, `decisiondate` — the board's decision, such as `GRANTED`, `GRANTED/PROV` or `Moot`. `proviso` — conditions of the decision, as free text.
- `scheduleddate`, `meetingnumber`, `meetingresult`, `agendadescription`, `meetinginstructions` — the hearing. `scheduleddate` can be in the future.
- `createddate`, `completeddate` — the appeal record.
- `primaryappellant`, `appellanttype` — who appealed. `appealgrounds` — the applicant's comments. `See Attached` is common.
- `relatedpermit`, `relatedcasefile` — the permit or case that the appeal is about.
- `coordinatingrco` — the Registered Community Organization that coordinates, on zoning appeals.
- `acceleratedappeal`, `posse_jobid` — null on the HANSEN rows. `internaljobid` — null on the ECLIPSE rows. `council_district` — null on most rows.
- `opa_account_num`, `opa_owner`, `address`, `unit_type`, `unit_num`, `zip`, `addressobjectid`, `parcel_id_num`, `censustract` — the place.
- `geocode_x`, `geocode_y` — projected coordinates, not longitude and latitude. Use `geometry` for maps and joins.
- `systemofrecord` — `HANSEN` or `ECLIPSE`. `gdb_geomattr_data` — null on every row.

## Data quality & usage notes

The table holds the appeals from 2007 on, in one file. The HANSEN and ECLIPSE rows use different values in several columns. Normalize the case of `appealstatus` and `decision` before you count.

Some rows carry the placeholder address `DATA CONVERSION ONLY 1` and the zip `12345-1234`. A few rows have no geometry.

`li_court_appeals` joins on `appealnumber`. A `relatedpermit` such as `ZP-2025-...` can join to `permitnumber` in the `li_permits` year file of the year the permit was issued. Only about a quarter of the 2025 permit numbers match the 2025 permits file.

## Example queries

Appeals per board and year created:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT simplifiedappealtype, year(createddate) AS year, count(*) AS appeals
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_appeals/li_appeals.parquet')
GROUP BY 1, 2 ORDER BY 2 DESC, 3 DESC;
```

Zoning Board decisions, with the case of the value normalized:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT upper(decision) AS decision, count(*) AS appeals
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_appeals/li_appeals.parquet')
WHERE simplifiedappealtype = 'ZBA'
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`li_appeals.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/licenses-and-inspections-appeals-of-code-violations-and-permit-refusals/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
