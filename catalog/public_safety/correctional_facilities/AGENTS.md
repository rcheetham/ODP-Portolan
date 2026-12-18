# AGENTS.md — Correctional Facilities Locations (areas)

Guidance for AI agents and LLMs working with this collection.

## Overview

These layers illustrate 10 correctional facilities in the City, administered by the Philadelphia Prisons System. This collection mirrors the `Correctional_Facilities` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/correctional_facilities/correctional_facilities.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one correctional facility site.

- `facility1` — the facility name. It is unique.
- `facility2` — a second program on the site, or a single space.
- `address`, `zip_code` — the site address. Two facilities share one address.
- `warden_nam`, `warden_pho` — the warden and the phone number. One warden is listed for several facilities.
- `inmate_typ` — the population, such as `Adult M` or `Adult F`.
- `inmate_avg` — the average population.
- `staff` — the staff count. It is `0` on most rows.

## Data quality & usage notes

A `staff` value of `0` means that the count is not recorded. `correctional_facilities_points` is a separate point layer with different names.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT facility1, inmate_typ, inmate_avg
FROM read_parquet(getvariable('base') || '/public_safety/correctional_facilities/correctional_facilities.parquet')
ORDER BY inmate_avg DESC;
```

## Versions

`correctional_facilities.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/correctional-facilities-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
