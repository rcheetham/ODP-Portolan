# AGENTS.md — Watercourses Designated for Protection (polygons)

Guidance for AI agents and LLMs working with this collection.

## Overview

Hydrographic features included in Philadelphia Hydrology Map. This map was officially adopted by City Council as the official map of Philadelphia Watercourses Designated for Protection on September 13th, 2012. This collection mirrors the `Zoning_Hydrology_Poly_2012` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/watercourses_protected_polygons/watercourses_protected_polygons.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one reach of a creek that the City designates for protection. The column names are cut to ten characters.

- `CREEK_NAME` — such as `Poquessing Creek`, `Pennypack Creek` or `Byberry Creek`.
- `WATERSHED` — such as `Poq`, `Ppk` or `Wiss`.
- `SUBSHED` — one of `Cresheim Creek` or `Wissahickon Creek`. `Cresheim Creek` is most rows. Null on most rows.
- `SEGMENT_ID` — such as `PPU_RRR`, `FRCK` or `PPPR05`. Null on some rows.
- `REACH_ID` — such as `PPU_RRR`, `PPMS68` or `FRCK`. Null on some rows.
- `INF1` — such as `Culverted`, `Bridge` or `Impoundment`. Null on most rows.
- `INF2` — `Yes` on every row that has a value. Null on most rows.
- `INF3` — such as `Both Bank`, `Left` or `Right`. Null on most rows.
- `INF4` — one of `Disconnected`, `Connected` or `Headwater`. `Disconnected` is most rows. Null on most rows.
- `INF_ID` — such as `WSbri464`, `WScul675` or `WScul697`. Null on most rows.
- `SOURCE` — one of `oow` or `ASC`. `oow` is most rows. Null on most rows.
- `GNIS_NAME` — such as `Byberry Creek`, `Poquessing Creek` or `Walton Run`. Null on most rows.
- `GNIS_ID` — such as `01198146`, `01193151` or `01190565`. Null on most rows.
- `MON_ID` — such as `PPPR010`, `PQB312` or `PQB025`. Null on some rows.
- `RESTORATION_ID` — such as `Wise's Mill`, `Bell's Mill` or `Reach 05`. Null on most rows.
- `FACILITYID` — such as `PPU_RRR`, `FRCK` or `PPPR05`. Null on some rows.
- `EDITOR` — `MEM` on every row that has a value. Null on most rows.
- `EDIT_DATE` — from 2011 to 2012. Null on most rows.
- `NOTES` — such as `m` or `C`. Null on some rows.
- `CLASS` — such as `Tributary`, `Culverted Tributary` or `Impoundment`. `Tributary` is most rows.
- `MUNI`, `RIVERMILE` — each holds one value on every row, so they carry no information.
- `COUNTY`, `LABEL`, `ORDER_SHREVE`, `ORDER_STRAHLER`, `UREACHID` — null on every row.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

## Example queries

Rows per `WATERSHED`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "WATERSHED", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/watercourses_protected_polygons/watercourses_protected_polygons.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/watercourses_protected_polygons/watercourses_protected_polygons.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`watercourses_protected_polygons.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-watercourses-designated-for-protection/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
