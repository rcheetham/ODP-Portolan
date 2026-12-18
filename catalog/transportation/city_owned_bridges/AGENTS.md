# AGENTS.md — City Owned Bridges

Guidance for AI agents and LLMs working with this collection.

## Overview

This layer identifies the point locations of the city owned bridges that are maintained by the Bridge Division of the City of Philadelphia Streets Department.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/city_owned_bridges/city_owned_bridges.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `bridge_num` — the bridge number as text. It is unique. `bridge_n_1` holds the same value on every row. All but one match `bridge_num` in `bridge_locations`.
- `carrying`, `over_`, `location` — what the bridge carries, what it crosses and where it is.
- `indicator` — `Active` or `Closed`.
- `type` — the structure type, such as `Concrete on Steel`.
- `max__posti`, `posting_re` — the posted weight limit and its note, such as `CLOSED` or `One Lane Bridge`. The text `None` means no posting.
- `minimum_cl` — the minimum clearance, or `Not Applicable`.
- `maintenanc` — `Streets Department` on every row.
- `source`, `status`, `qaqc`, `date_`, `comments` — editing fields. `date_` is `0` and `comments` is a single space on every row.

## Data quality & usage notes

`max__posti` holds the text `None`, not a null.

## Example queries

Closed or posted bridges:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT bridge_num, carrying, over_, indicator, posting_re
FROM read_parquet(getvariable('base') || '/transportation/city_owned_bridges/city_owned_bridges.parquet')
WHERE indicator = 'Closed' OR trim(posting_re) <> ''
ORDER BY 1;
```

## Versions

`city_owned_bridges.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is as needed ([source](https://opendataphilly.org/datasets/city-owned-bridges/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
