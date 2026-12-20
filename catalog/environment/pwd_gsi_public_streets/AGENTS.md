# AGENTS.md — Green Stormwater Infrastructure Public Projects (streets)

Guidance for AI agents and LLMs working with this collection.

## Overview

Point and line geometric features representing planned and completed Green Stormwater Infrastructure (GSI). This collection mirrors the `GSI_Public_Projects_Street` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_gsi_public_streets/pwd_gsi_public_streets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

GSI is green stormwater infrastructure. The `smp_*` and practice columns count the stormwater management practices of each project.

- `projectid` — from `1` to `1774`.
- `projectname` — such as `Jefferson Street`, `24th St and Wolf St (Smith Playground)` or `56th St Tree Canopy Enhancements`.
- `worknumber` — such as `50038`, `50032` or `50037`.
- `statuscategory` — such as `Constructed`, `In Design` or `In Construction`. `Constructed` is most rows.
- `primaryprogramname` — such as `Streets`, `Open Space,Streets` or `Open Space`. `Streets` is most rows. Null on some rows.
- `smp_treetrench` — from `0` to `17`. Null on some rows.
- `smp_planter` — such as `0`, `1` or `4`. `0` is most rows. Null on some rows.
- `smp_bumpout` — from `0` to `12`. Null on some rows.
- `smp_raingarden` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `smp_basin` — one of `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `smp_infiltrationstoragetrench` — from `0` to `25`. Null on some rows.
- `smp_perviouspaving` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `smp_swale` — such as `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `smp_wetland` — `0` on every row that has a value. Null on some rows.
- `smp_cisternrainbarrel` — `0` on every row that has a value. Null on some rows.
- `smp_greenroof` — `0` on every row that has a value. Null on some rows.
- `smp_stormwatertree` — such as `0`, `10` or `11`. `0` is most rows. Null on some rows.
- `smp_drainagewell` — one of `0`, `1` or `2`. `0` is most rows. Null on some rows.
- `smp_greengutter` — one of `0` or `1`. `0` is most rows. Null on some rows.
- `smp_blueroof` — `0` on every row that has a value. Null on some rows.
- `smp_depaving` — `0` on every row that has a value. Null on some rows.
- `smp_inletdisconnection` — `0` on every row that has a value. Null on some rows.
- `status` — such as `Closed` or `Construction-Substantially Complete`.
- `smpdata_phase` — such as `Designed`, `Built` or `Estimated`.
- `worktype` — such as `GSI New Construction` or `GSI Reconstruction`. `GSI New Construction` is most rows. Null on some rows.
- `zip_code` — such as `19143`, `19131` or `19140`.
- `council_district` — such as `3`, `5` or `4`.
- `gsiip_district` — such as `1`, `4` or `3`.
- `outreach_contact` — such as `PWD Water Info`, `Olivia Boon` or `Skye Neulight`.
- `outreach_email` — such as `water.projects@phila.gov` or `waterinfo@phila.gov`. `water.projects@phila.gov` is most rows.
- `project_page_link` — such as `https://water.phila.gov/projects/`, `https://water.phila.gov/projects/p50090/` or `https://water.phila.gov/projects/p50168/`. `https://water.phila.gov/projects/` is most rows.
- `locationtype`, `project_type` — each holds one value on every row, so they carry no information.
- `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is multilinestring or linestring.

## Example queries

Rows per `gsiip_district`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "gsiip_district", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_public_streets/pwd_gsi_public_streets.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_public_streets/pwd_gsi_public_streets.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pwd_gsi_public_streets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-public-projects/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
