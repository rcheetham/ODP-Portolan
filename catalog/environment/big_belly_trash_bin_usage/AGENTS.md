# AGENTS.md — Big Belly Trash Bin Usage

Guidance for AI agents and LLMs working with this collection.

## Overview

Collections of the City's BigBelly trash bins from January 1 to June 17, 2014. Each row has a bin serial number, a stream type, a collection timestamp, and the fill level when the bin was collected. The Carto table has no geometry. Most rows carry the bin location as text in `invalid_the_geom`.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/big_belly_trash_bin_usage/big_belly_trash_bin_usage.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `sn` — the bin's serial number. Nearly a thousand bins appear.
- `timestamp` — the date and time of the collection, from 1 January to 17 June 2014.
- `level` — the fill level at collection: `GREEN`, `YELLOW` or `RED`. The City metadata catalog says green is fairly empty and red is full.
- `streamtype` — `Trash` on every row.
- `invalid_the_geom` — the location as text, `(latitude, longitude)`, such as `(39.9520373, -75.159109)`. Some rows hold `(0, 0)`.
- `the_geom`, `the_geom_webmercator` — empty text columns from the Carto table. `cartodb_id` — the row id.

## Data quality & usage notes

The City metadata catalog lists `Lat` and `Long` columns. The Carto table does not have them. It has the location in `invalid_the_geom` instead, and the table has no geometry. Parse the text to map it, and drop the `(0, 0)` rows.

One timestamp in early June holds a few thousand rows, far more than any other. Count those rows with care.

## Example queries

Collections per bin and fill level, with the location parsed from the text:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT sn,
       any_value(CAST(split_part(trim(invalid_the_geom, '()'), ',', 2) AS DOUBLE)) AS lon,
       any_value(CAST(split_part(trim(invalid_the_geom, '()'), ',', 1) AS DOUBLE)) AS lat,
       count(*) FILTER (WHERE level = 'RED') AS red,
       count(*) AS collections
FROM read_parquet(getvariable('base') || '/environment/big_belly_trash_bin_usage/big_belly_trash_bin_usage.parquet')
WHERE invalid_the_geom <> '(0, 0)'
GROUP BY 1 ORDER BY 4 DESC
LIMIT 20;
```

## Versions

`big_belly_trash_bin_usage.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/big-belly-trash-bin-usage/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
