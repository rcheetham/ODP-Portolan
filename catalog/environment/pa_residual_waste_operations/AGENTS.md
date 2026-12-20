# AGENTS.md — PA Residual Waste Operations

Guidance for AI agents and LLMs working with this collection.

## Overview

Point locations and names of Residual Waste Operations, a PA Department of Environmental Protection primary facility type related to the Waste Management Residual Waste Program. Residual waste is waste generated at an industrial, mining, or wastewater treatment facility.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pa_residual_waste_operations/pa_residual_waste_operations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one waste site that the Pennsylvania Department of Environmental Protection permits. The column names are cut to ten characters.

- `ORGANIZATI` — such as `Unavailable`, `NEW ENTERPRISE STONE & LIME CO INC` or `BFI ORGANICS`.
- `CLIENT_NAM` — such as `Unavailable`, `REIFSNEIDER HENRY` or `NEW ENTERPRISE STONE & LIME CO INC`.
- `SITE_NAME` — such as `WARD MFG PLT 1 & 2`, `FIRST QUALITY TISSUE LLC` or `SUNBURY GENERATION LP`.
- `PRIMARY_FA` — such as `RESIDUAL WASTE OPERATION`, `FIRST QUALITY TISSUE LOCK HAVEN PLT` or `WARD MFG PLANTS 1&2`.
- `CLIENT_ID` — from `0` to `400089`.
- `SITE_ID` — from `87` to `888011`.
- `PRIMARY__1` — from `904` to `893556`.
- `SUB_FACILI` — such as `RW/GEN`, `RESIDUAL WASTE GENERATOR` or `GENERATOR`.
- `SUB_FACI_1` — from `2933` to `1483027`.
- `PRIMARY__3` — one of `CAPTIVE`, `Unavailable` or `NON-CAPTIVE`. `CAPTIVE` is most rows.
- `OTHER_FACI` — such as `PAD150745974`, `PAD041529744` or `PAD000765867`.
- `SUB_FACI_2` — such as `GENERATOR`, `PROCESSING FACILITY` or `LANDFILL`.
- `SOTHER_FID` — such as `PAD150745974`, `PAD000765867` or `PAD041529744`.
- `SITE_STATU` — such as `ACTIVE`, `INACTIVE` or `ABANDONED`. `ACTIVE` is most rows.
- `PRIMARY__4` — such as `ACTIVE`, `INACTIVE` or `UNPERMITTED INACTIVE`. `ACTIVE` is most rows.
- `SUB_FACI_3` — such as `ACTIVE`, `INACTIVE` or `DEP ABANDONED LIST`. `ACTIVE` is most rows.
- `COMPLIANCE` — one of `YES` or `NO`. `YES` is most rows.
- `PRIMARY__2`, `CLIENT_REL` — each holds one value on every row, so they carry no information.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.
Some rows have no geometry.

The rows cover the whole of Pennsylvania. `Unavailable` is a placeholder in several text columns.

## Example queries

Rows per `SUB_FACI_2`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "SUB_FACI_2", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pa_residual_waste_operations/pa_residual_waste_operations.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pa_residual_waste_operations/pa_residual_waste_operations.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_residual_waste_operations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dep-residual-waste-operations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
