# AGENTS.md — PA Rail Lines

Guidance for AI agents and LLMs working with this collection.

## Overview

Rails Lines within Pennsylvania.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/pa_rail_lines/pa_rail_lines.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `RR_CLASS` — such as `Class I`, `Class III` or `Class II`.
- `COUNTY_NUM` — such as `02`, `04` or `21`.
- `RR_OPERRR` — such as `NS`, `CSXT` or `URR`.
- `RR_DIVISIO` — such as `Harrisburg` or `Pittsburgh`.
- `RR_LINENAM` — such as `Conway Yard` or `Enola Yard`.
- `RR_TRACKS_` — such as `1`, `0` or `2`. `1` is most rows.
- `TRACK_TYPE` — such as `Yard`, `Industrial Lead - Minor` or `Main - Primary`.
- `TRACK_USE` — such as `Freight`, `Local Line Haul` or `Regional`. `Freight` is most rows.
- `NON_OPER_O` — such as `CSXT` or `SEDA`.
- `TRACK_RIGH` — such as `AMTK` or `BPRR`.
- `TRACK_RI_1` — such as `CPKC` or `NYSW`.
- `TRACK_RI_2` — such as `CPKC` or `NS`.
- `LEASE_OPER` — such as `AVR` or `BPRR`.
- `PARENT_ORG` — such as `GWI` or `PR`.
- `REF_TRACK_` — such as `Yard Track` or `Main`.
- `GPID` — unique on every row, such as `1`.
- `COUNTY_NAM` — such as `ALLEGHENY`, `BEAVER` or `CUMBERLAND`.
- `GIS_UPDATE`, `GIS_GEOMET`, `LEN` — each holds one value on every row, so they carry no information.
- `Shape` — null on every row.
- `Shape_Length`, `Shape_Leng` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
The geometry is linestring.

## Example queries

Rows per `TRACK_USE`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "TRACK_USE", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_rail_lines/pa_rail_lines.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/pa_rail_lines/pa_rail_lines.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_rail_lines.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-rail-lines/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
