# AGENTS.md — Zoning Base Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of Philadelphia's zoning base districts under the code enacted in December 2011 and effective 22 August 2012.

A base district sets what may be built on a parcel and how it may be used. Read it with [zoning_overlays](../zoning_overlays), which layer extra rules on top.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/zoning_basedistricts/zoning_basedistricts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `long_code` — district code with dashes, e.g. `RSA-5`. Joins to `zoning_descriptions.new_code`.
- `code` — the same code without dashes, e.g. `RSA5`. This is what the styles key on.
- `zoninggroup` — four broad families: Residential/Multi-Family/Residential Mixed-Use, Commercial/Commercial Mixed-Use, Industrial/Industrial Mixed-Use, and Special Purpose. Residential polygons are the most numerous and Special Purpose the fewest.
- `pending`, `pendingbill`, `pendingbillurl` — legislation that would change this district.
- `sunset_date`, `sunsetbillnum`, `sunsetbilllink` — when a district expires and the bill that set that date.
- `citycor` — flag whose meaning the publisher does not document.

Every distinct code present in the data resolves through [zoning_descriptions](../zoning_descriptions). The most common are RSA-5, CMX-2, RM-1, and CMX-1. The first example query below counts polygons per code.

## Data quality & usage notes

This is the current vintage. The publisher also releases 2015, 2016, 2020, 2021, and 2025 layers, which this catalog does not carry.

`pendingbillurl` and `sunsetbilllink` point at city legislative records that move independently of this dataset, so some links go stale.

Polygons partition the city, so a point falls in exactly one base district.

## Example queries

Zoning codes with readable names. Every row matches:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT z.long_code, d.code_description, count(*) AS polygons
FROM read_parquet(getvariable('base') || '/land_use_zoning/zoning_basedistricts/zoning_basedistricts.parquet') z
JOIN read_parquet(getvariable('base') || '/land_use_zoning/zoning_descriptions/zoning_descriptions.parquet') d
  ON z.long_code = d.new_code
GROUP BY 1, 2 ORDER BY 3 DESC;
```

Zoning mix within one council district:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT z.zoninggroup, count(*) AS polygons
FROM read_parquet(getvariable('base') || '/land_use_zoning/zoning_basedistricts/zoning_basedistricts.parquet') z
JOIN read_parquet(getvariable('base') || '/boundaries/council_districts_2024/council_districts_2024.parquet') c
  ON ST_Intersects(c.geometry, ST_Centroid(z.geometry))
WHERE c.district = '5'
GROUP BY 1 ORDER BY 2 DESC;
```

Districts with pending legislation:

```sql
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT long_code, pendingbill, pendingbillurl
FROM read_parquet(getvariable('base') || '/land_use_zoning/zoning_basedistricts/zoning_basedistricts.parquet')
WHERE pendingbill IS NOT NULL
LIMIT 20;
```

## Earlier editions

The archive holds 15 earlier editions of the base districts. `collection.json`
gives each as a `version-<version>` asset, with `odp:edition` as its label.

| Edition | Source | Zoning code |
|---|---|---|
| `2001-10`, `2009-12` | the historic zoning files on OpenDataPhilly | before August 2012 |
| `2012-07` | the City service `Zoning_PreAug2012` | before August 2012 |
| `2012-08` | the historic zoning file of August 2012 | from August 2012 |
| `2015-03` to `2025-12` | the City's yearly snapshot services | from August 2012 |

- Each edition has the columns of the current file. A column that an edition
  does not have is null.
- The editions before August 2012 have only `code`. The old `CATEGORY` column
  is dropped. Their codes, such as `R10A` and `C2`, are from the old zoning
  code. They do not join to
  [zoning_descriptions](../zoning_descriptions/AGENTS.md).
- In `2001-10` and `2009-12`, some small polygons have no `code`.
- In `2025-12`, one polygon has an empty geometry.
- `2015-03` to `2020-06` have no `sunset_date`, `sunsetbillnum` or
  `sunsetbilllink`. `2022-12` and `2023-03` also had edit-tracking columns,
  which are dropped.

The base district of City Hall in each era of the zoning code:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT regexp_extract(filename, '([0-9]{4}-[0-9]{2})', 1) AS edition, code, long_code
FROM read_parquet([getvariable('base') || '/land_use_zoning/zoning_basedistricts/versions/2001-10.parquet',
                   getvariable('base') || '/land_use_zoning/zoning_basedistricts/versions/2012-08.parquet',
                   getvariable('base') || '/land_use_zoning/zoning_basedistricts/versions/2025-12.parquet'],
                  filename = true)
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526))
ORDER BY 1;
```

The area of each old zoning code in October 2001, in square miles:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT code, round(sum(ST_Area(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', always_xy := true))) / 27878400, 2) AS sq_mi
FROM read_parquet(getvariable('base') || '/land_use_zoning/zoning_basedistricts/versions/2001-10.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`zoning_basedistricts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The publisher states no update cadence
([source](https://opendataphilly.org/datasets/zoning-base-districts/)). The catalog checks the source daily and
records a new version at most every 7 days, and only when the rows changed.
See "Versions" in the [catalog guide](../../AGENTS.md) for a query that
compares two versions.

## Related collections

- [zoning_descriptions](../zoning_descriptions) — the decoder for `long_code`.
- [zoning_overlays](../zoning_overlays) — additional rules stacked on top.
- [land_use](../land_use) — actual use, against permitted use here.
