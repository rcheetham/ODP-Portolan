# AGENTS.md — Political Ward Divisions

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of the ward divisions (subunits of wards) in Philadelphia. The first two digits of a four-digit division identifier give the ward.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/political_divisions/political_divisions.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `division_num` — four digits, the ward then the division, both zero-padded: `"0101"` is ward 1, division 1. It is unique per row.
- `short_div_num` — the division part alone, two digits.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

Election results and polling places identify precincts by this four-digit code.

Divisions are redrawn from time to time. This collection holds the current lines only.

## Example queries

Find the division that contains a point (City Hall):

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT division_num
FROM read_parquet(getvariable('base') || '/boundaries/political_divisions/political_divisions.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Earlier editions

The archive holds 11 earlier editions of the division boundaries, from 2005 to
September 2019. They came from the historic ward division files on
OpenDataPhilly. An edition is named for the year, or the year and month, in
its file name: `2005`, `2008-12`, `2009`, `2010`, `2011`, `2012-09`,
`2013-02`, `2016`, `2018-01`, `2018-08` and `2019-09`. The files between 2020
and 2025 are not available. `collection.json` gives each edition as a
`version-<version>` asset, with `odp:edition` as its label.

- Each edition has the columns of the current file. `objectid`,
  `Shape__Area` and `Shape__Length` are null.
- Before 2018, `division_num` comes from `WARD_DIVSN`. `short_div_num` is the
  old `DIVSN` number written with two digits, as the current file writes it.
  From 2018, both come from `DIVISION_N` and `SHORT_DIV_`.
- In `2005` and `2008-12`, divisions `0815` and `5207` are each on two rows.
  Each row is one part of the division. Group by `division_num` to count
  divisions.
- In `2018-01`, `2018-08` and `2019-09`, division `1301` has `short_div_num`
  `13`. The other divisions end with their `short_div_num`.

The division that held City Hall in 2005:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT division_num, short_div_num
FROM read_parquet(getvariable('base') || '/boundaries/political_divisions/versions/2005.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

The rows of the divisions that are split in 2005:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT division_num, count(*) AS parts
FROM read_parquet(getvariable('base') || '/boundaries/political_divisions/versions/2005.parquet')
GROUP BY 1 HAVING count(*) > 1;
```

## Versions

`political_divisions.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/political-ward-divisions/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
