# AGENTS.md — PA Municipal Waste Operations

Guidance for AI agents and LLMs working with this collection.

## Overview

Data includes point-locations and names of Municipal Waste Operations, or a PA Department of Environmental Protection primary facility type related to the Waste Management Municipal Waste Program. Related subtypes included are composting facilities, abandoned landfills, active landfills, and transfer stations.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pa_municipal_waste_operations/pa_municipal_waste_operations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one waste site that the Pennsylvania Department of Environmental Protection permits. The column names are cut to ten characters.

- `ORGANIZATI` — such as `Unavailable`, `PHILA WATER DEPT` or `BFI ORGANICS`.
- `CLIENT_NAM` — such as `Unavailable`, `PHILA WATER DEPT` or `BFI ORGANICS`.
- `SITE_NAME` — such as `ELEPHANT SEPTIC TANK SVC INC`, `BRUNNER ISLAND` or `MUSSER SLUDGE FARMS`.
- `PRIMARY_FA` — such as `PP AND L BRUNNER ISLAND`, `MUNICIPAL WASTE OPERATION` or `BIOSOLIDS APPLICATION FARMS`.
- `CLIENT_ID` — from `0` to `999999`.
- `SITE_ID` — from `65` to `888566`.
- `PRIMARY__1` — from `104` to `892491`.
- `SUB_FACILI` — such as `PP AND L BRUNNER ISLAND`, `LANDFILL` or `MW/LF`.
- `SUB_FACI_1` — from `218` to `1479097`.
- `PRIMARY__3` — one of `Unavailable`, `NON-CAPTIVE` or `CAPTIVE`. `Unavailable` is most rows.
- `OTHER_FACI` — such as `3-102`, `603394` or `5-116`.
- `SUB_FACI_2` — such as `LANDFILL - ABANDONED`, `LAND APPLICATION` or `LANDFILL`.
- `SOTHER_FID` — such as `3-102`, `603394` or `603285`.
- `CLIENT_REL` — one of `Owner` or `N/A`. `Owner` is most rows.
- `SITE_STATU` — such as `ABANDONED`, `ACTIVE` or `INACTIVE`.
- `PRIMARY__4` — such as `INACTIVE`, `ACTIVE` or `UNPERMITTED INACTIVE`. `INACTIVE` is most rows.
- `SUB_FACI_3` — such as `ABANDONED`, `INACTIVE` or `ACTIVE`.
- `COMPLIANCE` — one of `YES` or `NO`. `YES` is most rows.
- `PRIMARY__2` — `MUNICIPAL WASTE OPERATION` on every row.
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
FROM read_parquet(getvariable('base') || '/environment/pa_municipal_waste_operations/pa_municipal_waste_operations.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pa_municipal_waste_operations/pa_municipal_waste_operations.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_municipal_waste_operations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dep-municipal-waste-operations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
