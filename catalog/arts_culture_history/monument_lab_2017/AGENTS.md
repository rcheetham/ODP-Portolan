# AGENTS.md — Speculative Monuments for Philadelphia: 2017 Citywide Exhibition

Guidance for AI agents and LLMs working with this collection.

## Overview

This data describes proposals for future monuments collected from Philadelphia residents and visitors to during Monument Lab events in May 2015 and Autumn 2017. Each proposal was transcribed and analyzed by the Monument Lab team, and is identified with the location of the proposed monument.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/monument_lab_2017/monument_lab_2017.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one monument proposal from the 2017 Monument Lab exhibition. `proposal_transcription` is the text of the proposal and `pid` is the proposal id. The point is the place the proposal names, not the place where it was collected.

- `pid` — unique on every row, such as `ch1`.
- `title` — such as `[Untitled]`, `Brotherly Love` or `?`.
- `location_transcription` — such as `City Hall`, `Center City` or `Penn Treaty Park`. Null on some rows.
- `coordinates` — such as `[-75.1656784, 39.9556166]`, `[-75.1777311, 39.9504338]` or `[-75.1657883, 39.9523789]`.
- `zipcode` — such as `19120`, `19143` or `19125`. Null on some rows.
- `gen_neighborhood` — such as `North Philadelphia`, `West Philadelphia` or `South Philadelphia`. Null on some rows.
- `age` — such as `11`, `12` or `13`. Null on some rows.
- `age_range` — such as `6-13`, `20-29` or `13-19`. Null on some rows.
- `image_file_name` — such as `ch_107.jpg`, `ch_108.jpg` or `mx_193.jpg`.
- `proposal_transcription` — such as `#NAME?`, `LOVE` or `Love`. Null on some rows.
- `topic` — such as `Unknown`, `Environment` or `Animals`. Null on some rows.
- `type` — such as `Other No Form`, `Sculpture Statue` or `Conceptual`. Null on some rows.
- `credit` — such as `Percia`, `Neil Izenberg` or `Sam`. Null on some rows.
- `twitter` — such as `yonayurwitart`, `Perciacat` or `chelseyloweco`. Null on most rows.
- `facebook` — such as `yonayurwitart`, `Richie McCloskey` or `@__ks7`. Null on most rows.

## Data quality & usage notes

The geometry is point.

52 proposals name places outside Philadelphia, such as Washington and New York. They keep their points, so the extent is very wide. Filter on a bounding box for a city map. Some `proposal_transcription` values are `#NAME?`, a spreadsheet error in the source.

## Example queries

Rows per `gen_neighborhood`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "gen_neighborhood", count(*) AS n
FROM read_parquet(getvariable('base') || '/arts_culture_history/monument_lab_2017/monument_lab_2017.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/arts_culture_history/monument_lab_2017/monument_lab_2017.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`monument_lab_2017.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/speculative-monuments-for-philadelphia/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
