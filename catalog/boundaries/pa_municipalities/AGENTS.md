# AGENTS.md — PA Municipality Boundaries

Guidance for AI agents and LLMs working with this collection.

## Overview

Boundaries of municipalities within Pennsylvania as delineated for the PennDOT Type 10 general highway maps. Additional information comes from the Pennsylvania Bureau of Municipal Services.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/boundaries/pa_municipalities/pa_municipalities.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The source is a PennDOT shapefile, so each column name is cut to ten characters, such as `MUNICIPAL1` or `C_LASTNAME`.

- `MSLINK` — unique on every row, such as `1`.
- `COUNTY` — such as `02`, `40` or `06`.
- `MUNICIPAL_` — such as `204`, `203` or `207`.
- `MUNICIPAL1` — such as `WASHINGTON`, `FRANKLIN` or `JACKSON`.
- `FIPS_MUN_C` — such as `00364`, `03264` or `06088`.
- `FED_AID_UR` — such as `1`, `4` or `2`.
- `FIPS_COUNT` — such as `003`, `079` or `011`.
- `FIPS_AREA_` — such as `00000`, `00009` or `00004`. `00000` is most rows.
- `FIPS_AREA1` — such as `PITTSBURGH` or `PHILADELPHIA`.
- `FIPS_SQ_MI` — from `0` to `193.9`.
- `FED_ID_NUM` — such as `23-6002834` or `23-6002869`.
- `CLASS_OF_M` — such as `2TWP`, `BORO` or `1TWP`. `2TWP` is most rows.
- `ANSI_CODE` — such as `01214872`, `01215543` or `01217317`.
- `COUNTY_NAM` — such as `ALLEGHENY`, `LUZERNE` or `BERKS`.
- `DCED_ID` — such as `000000`, `010033` or `010063`.
- `DISTRICT_N` — such as `08`, `03` or `05`.
- `GEOID` — unique on every row, such as `4200100116`.
- `GNIS_PPL` — from `4200100116` to `4213387080`.
- `PLANNING_P` — such as `SPC`, `DVRPC` or `SEDA-COG`.
- `CTY_MUN_CO` — unique on every row, such as `01201`.
- `FIPS_MUN_P` — from `0` to `1526006`.
- `FIPS_MUN_1` — from `0` to `1603797`.
- `PSD_CODE` — such as `110912`, `160108` or `210703`.
- `PSD_CODE_2` — such as `010205` or `010407`.
- `PSD_CODE_3` — such as `361001` or `651505`.
- `GPID` — unique on every row, such as `84846`.
- `FIPS_STATE`, `GIS_GEOMET`, `AREA`, `LEN` — each holds one value on every row, so they carry no information.
- `GIS_UPDATE` — null on every row.
- `Shape_Leng`, `Shape_Area` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.
Some rows have no geometry.

The rows cover the whole of Pennsylvania. Filter to Philadelphia before you map the city.

## Example queries

Rows per `CLASS_OF_M`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "CLASS_OF_M", count(*) AS n
FROM read_parquet(getvariable('base') || '/boundaries/pa_municipalities/pa_municipalities.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "MSLINK", "COUNTY", "MUNICIPAL_", "MUNICIPAL1", "FIPS_MUN_C", "FED_AID_UR", "FIPS_COUNT", "FIPS_AREA_", "FIPS_AREA1", "FIPS_SQ_MI", "FED_ID_NUM", "CLASS_OF_M", "ANSI_CODE", "COUNTY_NAM", "DCED_ID"
FROM read_parquet(getvariable('base') || '/boundaries/pa_municipalities/pa_municipalities.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`pa_municipalities.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-municipality-boundaries/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
