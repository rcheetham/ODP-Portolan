# AGENTS.md — City Landmarks (points)

Guidance for AI agents and LLMs working with this collection.

## Overview

An inventory of cultural landmarks within Philadelphia, used to populate the City's basemap. This collection holds the landmark points.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/landmark_points/landmark_points.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `NAME` — the landmark name.
- `TYPE` — a numeric category code. `SUBTYPE` names the category, such as `"Place of Worship"` or `"Fountain / Monument / Statue"`. Use `SUBTYPE`.
- `PARENT_NAME`, `PARENT_SUBTYPE` — the larger landmark this one sits in, such as a university or park.
- `BIN` — the building identification number, when the landmark is a building.
- `PUBLIC_`, `LABEL` — `Y`/`N` flags for public display and labelling on the basemap.
- `ARCHIVE_DATE`, `ARCHIVE_REASON` — set when the publisher retired the landmark. Filter `ARCHIVE_DATE IS NULL` for current landmarks.
- `GLOBALID` — the publisher's unique id.
- `ADDRESS`, `SOURCE` — often null.
- `CREATOR`, `UPDATER`, `DATE_CREATED`, `DATE_UPDATED`, `OLDID`, `EDITOR_COMMENT` — edit-tracking fields. `CREATOR` and `UPDATER` hold staff user names.

## Data quality & usage notes

The points and the areas (`landmark_poly`) are separate inventories. A landmark can appear in one, the other, or both.

## Example queries

Current landmarks by category:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT SUBTYPE, count(*) AS landmarks
FROM read_parquet(getvariable('base') || '/arts_culture_history/landmark_points/landmark_points.parquet')
WHERE ARCHIVE_DATE IS NULL
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`landmark_points.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/city-landmarks/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
