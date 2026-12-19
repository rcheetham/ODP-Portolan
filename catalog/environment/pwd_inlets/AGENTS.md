# AGENTS.md — Water Inlets

Guidance for AI agents and LLMs working with this collection.

## Overview

This point layer contains all the wastewater and stormwater inlets in Philadelphia with latitude and longitude coordinates.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_inlets/pwd_inlets.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of a column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/). The catalog defines only `inlettype`.

- `facilityid` — the inlet. It is unique on every row.
- `system` — `COMBINED`, `STORM`, `GSWI` or `SANITARY`. The source does not expand `GSWI`.
- `inlettype` — a code such as `INLCTY4`. The `inlettype` description in `collection.json` lists the codes.
- `gratetype` — such as `UNK`, `NA` or `BISAFE`. It is `UNK` or null on most rows.
- `owner`, `operator` — such as `PWD`, `STATE` or `PRIV`. The two use different codes for the same agency, such as `AIRPRT` and `AIRP`.
- `year_installed`, `monthday_installed` — the install date in two parts. `year_installed` is `9999` on about one row in seven, and null on others. `monthday_installed` is text such as `1_1`. The source does not define these values.
- `x_coord`, `y_coord` — longitude and latitude. They equal the geometry.
- `rotation`, `subtype`, `symbolgroup`, `gps` — map symbol and capture attributes. `hydraulicid` — an id in the hydraulic model.
- `gdb_geomattr_data` — null on every row. `cartodb_id`, `objectid` — row ids from the Carto table.

## Data quality & usage notes

Every row has a point geometry.

## Example queries

Inlets per sewer system and owner:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT system, owner, count(*) AS inlets
FROM read_parquet(getvariable('base') || '/environment/pwd_inlets/pwd_inlets.parquet')
GROUP BY 1, 2 ORDER BY 3 DESC;
```

## Versions

`pwd_inlets.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-water-inlets/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
