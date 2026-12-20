# AGENTS.md — Watercourses Designated for Protection (lines)

Guidance for AI agents and LLMs working with this collection.

## Overview

Hydrographic features included in Philadelphia Hydrology Map. This map was officially adopted by City Council as the official map of Philadelphia Watercourses Designated for Protection on September 13th, 2012. This collection mirrors the `Zoning_Hydrology_Line_2012` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/watercourses_protected_lines/watercourses_protected_lines.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one reach of a creek that the City designates for protection. The column names are cut to ten characters.

- `CREEK_NAME` — such as `Poquessing Creek`, `Pennypack Creek` or `Byberry Creek`.
- `COUNTY` — such as `Philadelphia`, `Philadelphia | Bucks` or `Philadelphia | Delaware`. `Philadelphia` is most rows. Null on some rows.
- `WATERSHED` — such as `Poq`, `Ppk` or `Wiss`.
- `SUBSHED` — such as `Poquessing Creek`, `Pennypack Creek` or `Byberry Creek`. Null on some rows.
- `LABEL` — such as `Poquessing Creek`, `Pennypack Creek` or `Byberry Creek`. Null on some rows.
- `SEGMENT_ID` — such as `PPU_RRR`, `FRCK` or `PPPR05`.
- `REACH_ID` — such as `PPU_RRR`, `FRCK` or `PPPRA02`.
- `INF1` — such as `None`, `Culverted` or `Bridge`. `None` is most rows. Null on some rows.
- `INF2` — `Yes` on every row that has a value. Null on most rows.
- `INF3` — such as `Both Bank`, `Right` or `Left`. Null on most rows.
- `INF_ID` — such as `336` or `162`. Null on some rows.
- `SOURCE` — such as `PWD`, `oow` or `ASC`. `PWD` is most rows. Null on some rows.
- `GNIS_NAME` — such as `Poquessing Creek`, `Byberry Creek` or `Walton Run`. Null on most rows.
- `GNIS_ID` — such as `01193151`, `01198146` or `01190565`. Null on most rows.
- `MON_ID` — such as `PPPR010`, `PQB312` or `PP490`. Null on some rows.
- `RESTORATION_ID` — such as `Wise's Mill`, `Bell's Mill` or `GORG`. Null on most rows.
- `ORDER_SHREVE` — from `0` to `695`. Null on some rows.
- `ORDER_STRAHLER` — such as `1`, `4` or `2`. Null on some rows.
- `UREACHID` — such as `disconnected`, `WSKL06` or `WSMS102`. Null on most rows.
- `FACILITYID` — such as `PPU_RRR`, `FRCK` or `PPPR05`.
- `EDITOR` — one of `GIS`, `MEM` or `JP`. `GIS` is most rows.
- `EDIT_DATE` — from 2011 to 2012. Null on most rows.
- `RIVERMILE` — from `0` to `8.95165`.
- `CLASS` — such as `Tributary`, `Culverted Tributary` or `River`. `Tributary` is most rows.
- `MUNI` — `Philadelphia` on every row.
- `INF4`, `NOTES` — null on every row.
- `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is linestring or multilinestring.

## Example queries

Rows per `WATERSHED`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "WATERSHED", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/watercourses_protected_lines/watercourses_protected_lines.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/watercourses_protected_lines/watercourses_protected_lines.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`watercourses_protected_lines.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-watercourses-designated-for-protection/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
