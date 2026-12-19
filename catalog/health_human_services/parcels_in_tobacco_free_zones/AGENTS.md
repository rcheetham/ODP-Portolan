# AGENTS.md — Tobacco-Free School Zones (parcels in the zones)

Guidance for AI agents and LLMs working with this collection.

## Overview

Tobacco-free school zones included in the tobacco retailing regulations. This part of the regulation prohibits new tobacco retailer permits within 500 feet of any K-12 school property parcel. This collection mirrors the `ParcelsIntersectTobFreeZone` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/parcels_in_tobacco_free_zones/parcels_in_tobacco_free_zones.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one parcel inside a tobacco-free school zone.

- `parcelid` — the parcel. It is unique.
- `brt_id` — the OPA account number. Almost all match `parcel_number` in `opa_properties_public`.
- `tencode` — another parcel code. The City metadata catalog calls it the "OPA Tencode" and gives no more.
- `address` — the parcel address.

## Example queries

Parcels in the zone by OPA category:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT o.category_code_description, count(*) AS parcels
FROM read_parquet(getvariable('base') || '/health_human_services/parcels_in_tobacco_free_zones/parcels_in_tobacco_free_zones.parquet') z
JOIN read_parquet(getvariable('base') || '/property/opa_properties_public/opa_properties_public.parquet') o
  ON o.parcel_number = z.brt_id
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`parcels_in_tobacco_free_zones.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/tobacco-free-school-zones/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
