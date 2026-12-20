# AGENTS.md — PWD Stormwater Billing Parcels

Guidance for AI agents and LLMs working with this collection.

## Overview

The primary purpose of PWD_PARCEL layer is to calculate parcel-based stormwater charges for PWD customers under the new parcel-based stormwater billing program. The layer was created from the DOR_PARCELS layer in 2005 after it was decided that none of the other City parcel layers could meet the needs of PWD's stormwater billing program.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/property/pwd_parcels/pwd_parcels.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one parcel as the Water Department draws it for stormwater billing. `brt_id` is the OPA account. Nearly every `brt_id` joins to `parcel_number` in `opa_properties_public`. `num_brt` counts the OPA accounts on the parcel.

- `parcelid` — unique on every row, such as `1`.
- `tencode` — such as `2305500740`, `2800001121` or `6302000100`. Null on some rows.
- `address` — such as `740 S CHRISTOPHER COLUMBUS BLVD`, `1121 N DELAWARE AVE` or `100 PARKER AVE`. Null on some rows.
- `owner1` — such as `PHILADELPHIA HOUSING AUTH`, `CITY OF PHILA` or `PHILADELPHIA LAND BANK`. Null on some rows.
- `owner2` — such as `OF PHILADELPHIA` or `DEPT OF PUBLIC PROP`. Null on most rows.
- `bldg_code` — such as `O30`, `R30` or `SR`. Null on some rows.
- `bldg_desc` — such as `ROW 2 STY MASONRY`, `ROW B/GAR 2STY MASONRY` or `VAC LAND RES < ACRE`. Null on some rows.
- `brt_id` — such as `141000150`, `011000017` or `011000018`. Null on some rows.
- `num_brt` — such as `1`, `3` or `5`. `1` is most rows. Null on some rows.
- `num_accounts` — from `0` to `220`.
- `gross_area` — from `5` to `38455924`.
- `pin` — from `1001049225` to `1001691641`. Null on some rows.
- `parcel_id` — unique on every row, such as `1`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

## Example queries

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "parcelid", "tencode", "address", "owner1", "owner2", "bldg_code", "bldg_desc", "brt_id", "num_brt", "num_accounts", "gross_area", "pin"
FROM read_parquet(getvariable('base') || '/property/pwd_parcels/pwd_parcels.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`pwd_parcels.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-stormwater-billing-parcels/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
