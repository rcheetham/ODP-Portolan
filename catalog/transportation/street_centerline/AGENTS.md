# AGENTS.md — Street Centerlines

Guidance for AI agents and LLMs working with this collection.

## Overview

The Streets Department's street centerline, used citywide as a base layer. It is for reference only and does not represent exact engineering specifications.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/street_centerline/street_centerline.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `seg_id` — the segment id, unique per row. `bike_network.seg_id` joins to it.
- `stname` — the full street name, such as `"N BROAD ST"`. `pre_dir`, `st_name`, `st_type` and `suf_dir` are its parts. A blank part is a single space, not null.
- `st_code` — the street code. Every segment of one street shares it.
- `l_f_add`, `l_t_add`, `r_f_add`, `r_t_add` — the address ranges on the left and right sides. `l_hundred`, `r_hundred` give the hundred block.
- `zip_left`, `zip_right` — ZIP codes as integers. `0` and `88888` mean unknown.
- `class` — the Streets Department road class code. The codes are not documented in the dataset.
- `responsibl` — who maintains the street: `CITY`, `STATE`, `FAM` (Fairmount Park), `PRIVATE`, and others.
- `oneway` — `B` both ways, `FT` from-to, `TF` to-from, relative to the digitized direction.
- `length` — segment length from the publisher's projected data.
- `lpoly_`, `rpoly_`, `stcl2_`, `stcl2_id` — null on every row.
- `update_`, `newsegdate` — edit dates. Some `update_` values are `1899-12-30`, a placeholder.

## Data quality & usage notes

The publisher states that the centerline is for reference only and does not represent exact engineering specifications.

## Example queries

Total length by maintaining agency, in miles:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT responsibl, round(sum(ST_Length(ST_Transform(geometry, 'OGC:CRS84', 'EPSG:2272', true))) / 5280, 1) AS miles
FROM read_parquet(getvariable('base') || '/transportation/street_centerline/street_centerline.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`street_centerline.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the city last edited the rows.
The update frequency is unstated ([source](https://opendataphilly.org/datasets/street-centerlines/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
