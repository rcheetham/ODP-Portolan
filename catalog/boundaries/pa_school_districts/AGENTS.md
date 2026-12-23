# AGENTS.md — PA School Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

School districts as defined by Pennsylvania Department of Transportation, Bureau of Planning and Research, Cartographic Information Division.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/pa_school_districts/pa_school_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `ID` — unique on every row, such as `101`.
- `MSLINK` — unique on every row, such as `6358`.
- `SCHOOL_DIS` — unique on every row, such as `Abington Heights SD`.
- `IU_NUM` — such as `03`, `08` or `04`.
- `IU_NAME` — such as `ALLEGHENY IU 3`, `APPALACHIA IU 8` or `MIDWESTERN IU 4`.
- `PA_CTY_COD` — such as `02`, `46` or `06`.
- `CTY_NAME` — such as `ALLEGHENY`, `MONTGOMERY` or `BERKS`.
- `AUN_NUM` — such as `113363807`, `114060557` or `125232407`.
- `AVTS` — such as `BERKS CTC`, `LANCASTER COUNTY CTC` or `DELAWARE COUNTY AVTS`.
- `AVTS_SENDI` — such as `41`, `5` or `22`.
- `AUN_SCHDIS` — unique on every row, such as `101260303`.
- `SCHOOL_NAM` — unique on every row, such as `Abington`.
- `GPID` — unique on every row, such as `17001`.
- `AREA`, `LEN` — each holds one value on every row, so they carry no information.
- `Shape`, `GIS_UPDATE`, `GIS_GEOMET` — null on every row.
- `Shape_Leng`, `Shape_Length`, `Shape_Area` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The source metadata on PASDA lists no column definitions for this layer. The notes here are measured from the data.
The district that covers City Hall is `Philadelphia City SD`.
The geometry is polygon or multipolygon.

## Example queries

Rows per `IU_NUM`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "IU_NUM", count(*) AS n
FROM read_parquet(getvariable('base') || '/boundaries/pa_school_districts/pa_school_districts.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "ID", "MSLINK", "SCHOOL_DIS", "IU_NUM", "IU_NAME", "PA_CTY_COD", "CTY_NAME", "AUN_NUM", "AVTS", "AVTS_SENDI", "AUN_SCHDIS", "SCHOOL_NAM"
FROM read_parquet(getvariable('base') || '/boundaries/pa_school_districts/pa_school_districts.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`pa_school_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-school-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
