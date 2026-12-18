# AGENTS.md — Outdoor Advertising

Guidance for AI agents and LLMs working with this collection.

## Overview

Locational and relevant attribute data pertaining to billboard and outdoor advertising locations throughout the City of Philadelphia.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/land_use_zoning/li_outdoor_advertising/li_outdoor_advertising.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One point is one outdoor advertising sign.

- `ADDRESS_UPDATED`, `LOCATION_DESCRIPTION`, `PROPERTY_LOCATION` — where the sign is, such as `VISIBLE FROM I-95; NEAR RR` and `NW CORNER`.
- `LATITUDE`, `LONGITUDE` — the location as numbers.
- `OWNER` — the sign company, such as `CLEAR CHANNEL OUTDOOR`.
- `AD_TYPE` — the sign type, such as `FS 1` or `FREE-STANDING`. Spelling varies, and some values start with a space.
- `FACES`, `AD_AREA`, `COLUMNS` — faces, area in square feet, and columns.
- `FORMAT` — `STATIC` or `DIGITAL`.
- `HEIGHT` — free text in feet and inches, such as `68'`.
- `ZONING_PERMIT`, `BUILDING_PERMIT` — permit numbers as text, or `N/A`. Some are in spreadsheet number format, such as `1.25E+11`.
- `LAST_INSP_DATE`, `GOOD_COND_INSP`, `GOOD_COND_OWNER` — the last inspection. Dates run from 2011 to 2015.

## Data quality & usage notes

- The inspection data stops in 2015. Do not read it as the current condition of a sign.
- `HEIGHT` is text. Parse it before any numeric use.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT OWNER, FORMAT, count(*) AS signs
FROM read_parquet(getvariable('base') || '/land_use_zoning/li_outdoor_advertising/li_outdoor_advertising.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

`li_outdoor_advertising.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/outdoor-advertising/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
