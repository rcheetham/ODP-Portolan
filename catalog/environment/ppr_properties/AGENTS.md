# AGENTS.md — PPR Properties

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations and boundaries for properties that Philadelphia Parks and Recreation (PPR) has responsibility for or has a distinct role in the maintenance or management.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/ppr_properties/ppr_properties.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one Parks and Recreation site.

- `ppr_site_id` — the site, such as `P0189-S0000`. It is unique. `ppr_asset_id` is unique too.
- `ppr_park_id` — the park, such as `P0019`. A park can have several sites. `ppr_swimming_pools` uses the same park IDs.
- `site_name`, `label`, `park_name`, `official_name`, `alias` — names. `official_name` and `alias` are often empty.
- `property_classification` — such as `PARK`, `MANAGED_SITE` or `TRAFFIC_ISLAND_MEDIAN`.
- `ppr_use` — such as `RECREATION_SITE` or `SQUARE_PLAZA`.
- `acreage` — the site area in acres.
- `nested` — `Y` for a site inside another site.
- `program_sites` — `Y` for a site with programs.
- `address_911`, `alias_address`, `zip_code` — addresses. `zip_code` holds `0` on some rows.
- `ppr_prog_district`, `ppr_ops_district`, `council_district`, `police_district`, `ppr_ranger_district` — districts as text. Some hold `N/A` or two values such as `9;11`.

## Data quality & usage notes

Nested sites overlap their parent sites. Exclude `nested = 'Y'` before you sum `acreage`.

## Example queries

Acres by classification:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT property_classification, count(*) AS sites, round(sum(acreage)) AS acres
FROM read_parquet(getvariable('base') || '/environment/ppr_properties/ppr_properties.parquet')
WHERE nested = 'N'
GROUP BY 1 ORDER BY 3 DESC;
```

## Versions

`ppr_properties.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/ppr-properties/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
