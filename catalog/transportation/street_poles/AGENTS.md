# AGENTS.md — Street Poles

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer was developed to aid the Street Lighting Division in planning, referencing, and maintaining the active street poles within the City of Philadelphia. Examples include: providing information regarding group replacement projects and any individual edits, using tables from layer for billing, and aiding cityworks.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/street_poles/street_poles.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one pole on a street.

- `pole_num` — the pole number. A few repeat, and two rows are null.
- `type` — a pole type code, such as `WP`, `SNP` or `AEL`. The City metadata catalog lists each code in the `type` description in `collection.json`. For example, `WP` is "Wood Pole", `SNP` is "Sign Pole" and `AEL` is "Alley Pole".
- `owner` — such as `PECO` or `Streets`. Some values are a single space.
- `nlumin`, `lum_size`, `height` — the luminaires, their size code and the pole height in feet. Null on many rows.
- `bulb_type` — `LED`, `HPS` or `UNKNOWN`.
- `psip_status` — such as `COMPLETED` or `N/A`.
- `light_date` — a date from the source. Null on many rows.
- `pole_date`, `up_date` — dates from the source. They hold the same value on every row.
- `tap_id`, `block`, `plate` — inventory fields. `block` and `plate` are null on most rows.
- `oid` — `0` on every row.

## Example queries

Light fixtures by bulb type and owner:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT owner, bulb_type, count(*) AS poles
FROM read_parquet(getvariable('base') || '/transportation/street_poles/street_poles.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC LIMIT 10;
```

## Versions

`street_poles.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/street-poles/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
