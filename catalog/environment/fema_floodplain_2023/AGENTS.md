# AGENTS.md — FEMA Flood Plain (2023)

Guidance for AI agents and LLMs working with this collection.

## Overview

Federal Emergency Management Administration (FEMA) data clipped to Philadelphia. Please note, FEMA is moving away from solely using '100-year' and '500-year' flood terminology by emphasizing the more accurate and technical phrase '1-percent annual chance flood' for a 100-year flood and '0.2-percent annual chance flood' for a 500-year flood, focusing on the probability of occurrence rather than the time frame implied by the 'year' designation. This collection mirrors the `fema_floodplain_2023` service of the dataset.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/fema_floodplain_2023/fema_floodplain_2023.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

Each row is one flood hazard area from the FEMA flood insurance rate map. `fld_zone` is the FEMA zone.

- `fld_ar_id` — such as `420757_1051`, `420757_1052` or `420757_1055`.
- `fld_zone` — such as `X`, `AE` or `A`. `X` is most rows.
- `zone_subty` — such as `0.2 PCT ANNUAL CHANCE FLOOD HAZARD` or `AREA OF MINIMAL FLOOD HAZARD`.
- `sfha_tf` — one of `F` or `T`. `F` is most rows.
- `static_bfe` — such as `-9999`, `11` or `10`. `-9999` is most rows.
- `v_datum` — such as `NGVD29` or `NAVD88`.
- `len_unit` — such as `Feet`.
- `source_cit` — such as `420757_FIS1`, `420757_FIS2` or `420757_LOMC3`. `420757_FIS1` is most rows.
- `dfirm_id`, `version_id`, `study_typ`, `depth`, `velocity`, `vel_unit`, `ar_revert`, `ar_subtrv`, `bfe_revert`, `dep_revert`, `dual_zone` — each holds one value on every row, so they carry no information.
- `Shape__Area`, `Shape__Length` — computed by the source in its own coordinate system. The units are not stated. Measure the geometry instead.
- `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

`static_bfe` is `-9999` where no base flood elevation is set. Treat it as null.

## Example queries

Rows per `source_cit`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "source_cit", count(*) AS n
FROM read_parquet(getvariable('base') || '/environment/fema_floodplain_2023/fema_floodplain_2023.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "fld_ar_id", "fld_zone", "zone_subty", "sfha_tf", "static_bfe", "v_datum", "len_unit"
FROM read_parquet(getvariable('base') || '/environment/fema_floodplain_2023/fema_floodplain_2023.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`fema_floodplain_2023.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as released by fema ([source](https://opendataphilly.org/datasets/fema-flood-plain/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
