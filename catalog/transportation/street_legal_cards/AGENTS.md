# AGENTS.md — Street Legal Cards

Guidance for AI agents and LLMs working with this collection.

## Overview

Street Centerline Arcs with link to legal cards, which are a collection of cards containing the official record of the legal description and drawings of city streets.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/street_legal_cards/street_legal_cards.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One line is one street segment linked to a scanned legal card.

- `seg_id` — the street segment. Almost all match `seg_id` in `street_centerline`. A segment can have more than one card.
- `image_` — the image file, such as `LC006438.JPG`. One card can cover many segments.
- `link` — the URL of the image.
- `st_name`, `l_hundred`, `r_hundred` — the street and the hundred blocks.
- `moddate` — when the link was made. Dates run from 2013 to 2018.
- `status` — `GIS and Image Confirmed` on every row.

## Example queries

The cards for one street:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT DISTINCT image_, link
FROM read_parquet(getvariable('base') || '/transportation/street_legal_cards/street_legal_cards.parquet')
WHERE st_name = 'GERMANTOWN AVE'
LIMIT 5;
```

## Versions

`street_legal_cards.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/street-legal-cards/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
