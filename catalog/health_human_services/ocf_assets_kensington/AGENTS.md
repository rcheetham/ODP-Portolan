# AGENTS.md — OCF Assets Kensington

Guidance for AI agents and LLMs working with this collection.

## Overview

Office of Children and Families (OCF) assets are “brick-and-mortar” locations that offer OCF-funded services and resources. This includes Out-of-School Time, Truancy Intervention and Prevention Services, PHLpreK, and free meal sites as well as Juvenile Justice programs and Child Welfare Diversion services.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/ocf_assets_kensington/ocf_assets_kensington.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one Office of Children and Families site in Kensington.

- `site_name`, `address`, `zip_code` — the site.
- `council_di`, `police_dis`, `census_tra`, `cua` — the Council district, police district, census tract and a `cua` number. The source cuts the names to 10 characters and gives no aliases. `census_tra` is stored as a decimal number.
- `lon`, `lat` — the coordinates.
- `adult_educ`, `community_`, `cwo_preven`, `out_of_sch`, `extended_d`, `free_food_`, `juvenile_j`, `phlprek`, `tips_early` — `1` when the site offers the service and `0` when it does not. The description names Out-of-School Time, PHLpreK, free meal sites, Juvenile Justice and Child Welfare Diversion services.

## Example queries

Sites with free meals:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT site_name, address
FROM read_parquet(getvariable('base') || '/health_human_services/ocf_assets_kensington/ocf_assets_kensington.parquet')
WHERE free_food_ = 1
ORDER BY 1;
```

## Versions

`ocf_assets_kensington.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ocf-assets-kensington/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
