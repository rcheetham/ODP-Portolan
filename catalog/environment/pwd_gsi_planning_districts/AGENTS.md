# AGENTS.md — Green Stormwater Infrastructure Planning Districts

Guidance for AI agents and LLMs working with this collection.

## Overview

District planning areas for Green City, Clean Waters stormwater management strategic planning.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_gsi_planning_districts/pwd_gsi_planning_districts.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

GSI is green stormwater infrastructure. The `smp_*` and practice columns count the stormwater management practices of each project.

- `gsiip_district` — such as `4`, `1` or `2`.
- `pcpc_district` — unique on every row, such as `Central`.
- `public_acres` — from `12.9279` to `1460.2`.
- `private_acres` — from `26.3852` to `1688.66`.
- `council_districts` — such as `2, 3`, `3, 4` or `1, 2`.
- `pub_imp_acres` — from `12.9263` to `1460.02`.
- `priv_imp_acres` — from `26` to `1689`.
- `total_imp_acres` — from `39` to `3149`.
- `percent_imp` — from `51.4136` to `78.8027`.
- `acres` — from `68.7992` to `4514.96`.
- `globalid` — unique on every row, such as `02ccf3de-e956-4fea-9032-1deed07efb08`.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

## Example queries

Rows per `gsiip_district`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "gsiip_district", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_planning_districts/pwd_gsi_planning_districts.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "gsiip_district", "pcpc_district", "public_acres", "private_acres", "council_districts", "pub_imp_acres", "priv_imp_acres", "total_imp_acres", "percent_imp", "acres"
FROM read_parquet(getvariable('base') || '/environment/pwd_gsi_planning_districts/pwd_gsi_planning_districts.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`pwd_gsi_planning_districts.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-green-stormwater-infrastructure-planning-districts/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
