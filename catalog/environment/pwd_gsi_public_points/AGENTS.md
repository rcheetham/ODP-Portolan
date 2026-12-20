# AGENTS.md — Green Stormwater Infrastructure Public Projects (points)

Guidance for AI agents and LLMs working with this collection.

## Overview

Point and line geometric features representing planned and completed Green Stormwater Infrastructure (GSI). This collection mirrors the `GSI_Public_Projects_Point` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_gsi_public_points/pwd_gsi_public_points.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

GSI is green stormwater infrastructure. The `smp_*` and practice columns count the stormwater management practices of each project.

- `projectid` — unique on every row, such as `13`.
- `projectname` — such as `Small Sites & ROW Connections`, `1038 W TIOGA ST` or `16th Police District Parcels`.
- `worknumber` — such as `50077`, `50043` or `50044`.
- `statuscategory` — such as `Constructed`, `In Design` or `In Construction`. `Constructed` is most rows.
- `primaryprogramname` — such as `Open Space`, `Open Space,Streets` or `Facilities`. Null on some rows.
- `locationtype` — one of `Parcel` or `Point`. `Parcel` is most rows.
- `x` — from `2667471` to `2738687`.
- `y` — from `210719` to `273008`.
- `smp_treetrench` — from `0` to `15`. Null on some rows.
- `smp_planter` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `smp_bumpout` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `smp_raingarden` — such as `0`, `1` or `2`. Null on some rows.
- `smp_basin` — one of `0`, `1` or `3`. `0` is most rows. Null on some rows.
- `smp_infiltrationstoragetrench` — such as `1`, `0` or `2`. Null on some rows.
- `smp_perviouspaving` — one of `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `smp_swale` — one of `0`, `1` or `5`. `0` is most rows. Null on some rows.
- `smp_wetland` — one of `0` or `4`. `0` is most rows. Null on some rows.
- `smp_cisternrainbarrel` — `0` on every row that has a value. Null on some rows.
- `smp_greenroof` — one of `0` or `1`. `0` is most rows. Null on some rows.
- `smp_stormwatertree` — one of `0` or `26`. `0` is most rows. Null on some rows.
- `smp_drainagewell` — one of `0` or `2`. `0` is most rows. Null on some rows.
- `smp_greengutter` — `0` on every row that has a value. Null on some rows.
- `smp_blueroof` — `0` on every row that has a value. Null on some rows.
- `smp_depaving` — one of `0`, `1` or `5`. `0` is most rows. Null on some rows.
- `smp_inletdisconnection` — `0` on every row that has a value. Null on some rows.
- `status` — such as `Closed`, `Construction-Substantially Complete` or `Construction-Construction Started`.
- `smpdata_phase` — such as `Built`, `Designed` or `Estimated`.
- `worktype` — one of `GSI New Construction` or `GSI Reconstruction`. `GSI New Construction` is most rows.
- `zip_code` — such as `19124`, `19140` or `19145`.
- `council_district` — such as `7`, `2` or `5`.
- `gsiip_district` — such as `4`, `3` or `2`.
- `outreach_contact` — such as `Skye Neulight`, `Campbell Simmons` or `Daniel Schupsky`.
- `outreach_email` — one of `water.projects@phila.gov` or `waterinfo@phila.gov`. `water.projects@phila.gov` is most rows.
- `project_page_link` — such as `https://water.phila.gov/projects/`, `https://water.phila.gov/projects/p50110/` or `https://water.phila.gov/projects/p50166/`. `https://water.phila.gov/projects/` is most rows.
- `project_type` — `Green Stormwater Infrastructure` on every row.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

Rows per `council_district`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "council_district", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_public_points/pwd_gsi_public_points.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_public_points/pwd_gsi_public_points.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_gsi_public_points.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-public-projects/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
