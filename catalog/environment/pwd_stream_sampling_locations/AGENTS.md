# AGENTS.md — PWD Stream Sampling Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations where PWD has conducted surface water quality sampling and other types of stream assessments. Sampling activities may include water quality grab sampling, habitat assessment, and sampling of invertebrates, fish and algae from wadeable streams.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pwd_stream_sampling_locations/pwd_stream_sampling_locations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

- `site_id` — the sampling site, such as `PP1380`. It is unique. Most values in `mon_id` of `hydrographic_features_arc` match it.
- `creekname` — the stream, such as `Wissahickon Creek`.
- `loc_desc` — where the site is, such as `just US of Wissahickon conflu.`.

## Data quality & usage notes

Some sites are outside Philadelphia, in the upstream parts of the watersheds. One row has blank text fields.

## Example queries

Sites per stream:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT creekname, count(*) AS sites
FROM read_parquet(getvariable('base') || '/environment/pwd_stream_sampling_locations/pwd_stream_sampling_locations.parquet')
GROUP BY 1 ORDER BY 2 DESC LIMIT 10;
```

## Versions

`pwd_stream_sampling_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pwd-stream-sampling-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
