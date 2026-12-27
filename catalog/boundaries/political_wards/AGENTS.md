# AGENTS.md — Political Wards

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of the wards (political units) of Philadelphia, developed by the Office of the City Commissioners. Each ward contains no fewer than 10 and no more than 50 divisions.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/political_wards/political_wards.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ward_num` — the ward number as a **string** without a leading zero, `"1"` through `"66"`. Cast it to an integer to sort.
- `Shape__Area`, `Shape__Length` — computed by the publisher in Web Mercator, so they run about 1.7x larger than ground truth at Philadelphia's latitude. Measure from `geometry` instead.

## Data quality & usage notes

Ward divisions nest inside wards. The first two digits of `political_divisions.division_num` are the ward, zero-padded.

## Example queries

Divisions per ward:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT w.ward_num::INT AS ward, count(*) AS divisions
FROM read_parquet(getvariable('base') || '/boundaries/political_wards/political_wards.parquet') w
JOIN read_parquet(getvariable('base') || '/boundaries/political_divisions/political_divisions.parquet') d
  ON lpad(w.ward_num, 2, '0') = left(d.division_num, 2)
GROUP BY 1 ORDER BY 1;
```

## Earlier editions

The archive holds 12 earlier editions of the ward boundaries, from 2003 to
September 2019. They came from the historic ward files on OpenDataPhilly. An
edition is named for the year, or the year and month, in its file name:
`2003`, `2005`, `2008-12`, `2009`, `2010`, `2011`, `2012-09`, `2013-02`,
`2016`, `2018-01`, `2018-08` and `2019-09`. The files between 2020 and 2025
are not available. `collection.json` gives each edition as a
`version-<version>` asset, with `odp:edition` as its label.

- Each edition has the columns of the current file. `ward_num` comes from the
  `WARD` column of the old file. `objectid`, `Shape__Area` and `Shape__Length`
  are null.
- `ward_num` is unique in every edition and holds the numbers 1 to 66.

The ward that held City Hall in December 2008:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT ward_num
FROM read_parquet(getvariable('base') || '/boundaries/political_wards/versions/2008-12.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`political_wards.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/political-wards/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
