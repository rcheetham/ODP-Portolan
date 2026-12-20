# AGENTS.md — PA State House of Representatives Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes boundaries of Pennsylvania House of Representatives Legislative Districts, along with name and party affiliation of each district's legislator.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/elections_politics/pa_house_districts/pa_house_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The source is a PennDOT shapefile, so each column name is cut to ten characters, such as `MUNICIPAL1` or `C_LASTNAME`.

Each row is one legislative district with its legislator, as PennDOT recorded them. The names change after each election.

- `MSLINK` — unique on every row, such as `1`.
- `LEG_DISTRI` — unique on every row, such as `1`.
- `H_LASTNAME` — such as `Brown`, `Harris` or `Jones`.
- `H_FIRSTNAM` — such as `Joe`, `Brian` or `Jamie`.
- `HOME_COUNT` — such as `Philadelphia`, `Allegheny` or `Montgomery`.
- `PARTY` — one of `D` or `R`. `D` is most rows.
- `URL` — unique on every row.
- `GPID` — unique on every row, such as `6296`.
- `X_VALUE`, `Y_VALUE`, `AREA`, `LEN` — each holds one value on every row, so they carry no information.
- `GIS_UPDATE`, `GIS_GEOMET` — null on every row.
- `Shape_Leng`, `Shape_Area` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

The rows cover the whole of Pennsylvania. Filter to Philadelphia before you map the city.

## Example queries

Rows per `PARTY`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "PARTY", count(*) AS n
FROM read_parquet(getvariable('base') || '/elections_politics/pa_house_districts/pa_house_districts.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "MSLINK", "LEG_DISTRI", "H_LASTNAME", "H_FIRSTNAM", "HOME_COUNT", "PARTY", "URL"
FROM read_parquet(getvariable('base') || '/elections_politics/pa_house_districts/pa_house_districts.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`pa_house_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-state-house-of-representatives-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
