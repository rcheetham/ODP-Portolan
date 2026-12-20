# AGENTS.md — OPS Anti Violence and Overdose Prevention Grants (awards)

Guidance for AI agents and LLMs working with this collection.

## Overview

This dataset represents anti-violence and overdose prevention grants administered by the Office of Public Safety. Data includes the program location and ZIP codes served. This collection mirrors the `ops_all_grant_awards_data` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ops_grant_awards/ops_grant_awards.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one grant of the Office of Public Safety to a community organization.

- `id` — unique on every row, such as `1`.
- `program_name` — such as `Alternatives to Gun Violence` or `Cook, Eat, Connect, and Get Paid`.
- `org_name` — such as `AMANDLA, Inc. (Safe-Hub Philadelphia)`, `Black Muslim Men United` or `FamFrequency Productions Inc`.
- `program_address` — such as `1101 S 27th St` or `1300 W Hunting Park Ave`.
- `location_description` — such as `Black Squirrel Club`.
- `program_zip` — from `19050` to `19151`. Null on some rows.
- `center_city_zipcodes` — such as `19102 19103 19106 19107 19109` or `19107`.
- `north_philly_zipcodes` — such as `19120`.
- `northeast_philly_zipcodes` — such as `19124`.
- `northwest_philly_zipcodes` — such as `19144` or `19138`.
- `south_philly_zipcodes` — such as `19112 19145 19146 19147 19148` or `19146`.
- `southwest_philly_zipcodes` — such as `19143` or `19142`.
- `west_philly_zipcodes` — such as `19139` or `19131`.
- `grant_grouping` — such as `Violence Prevention` or `Community and Family Healing`. `Violence Prevention` is most rows.
- `grant_type` — such as `Community Expansion Grant (CEG) Cohort 3`.
- `status` — one of `Active` or `Inactive`. `Active` is most rows.
- `start_award_date` — such as `3/1/2025`, `1/15/2025` or `6/15/2026`.
- `end_award_date` — such as `12/15/2025`, `9/27/2025` or `9/30/2026`.
- `grant_amount` — from `4800` to `900000`.
- `community_and_family_healing` — one of `1` or `0`. `1` is most rows. Null on most rows.
- `substance_use_prevention` — one of `1` or `0`. `1` is most rows. Null on most rows.
- `overdose_prevention` — one of `0` or `1`. `0` is most rows. Null on most rows.
- `program_city`, `program_areas_served` — each holds one value on every row, so they carry no information.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.
Some rows have no geometry.

The `*_zipcodes` columns hold a list of ZIP codes separated by spaces.

## Example queries

Rows per `center_city_zipcodes`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "center_city_zipcodes", count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/ops_grant_awards/ops_grant_awards.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/public_safety/ops_grant_awards/ops_grant_awards.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`ops_grant_awards.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ops-anti-violence-and-overdose-prevention-grants/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
