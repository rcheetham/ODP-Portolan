# AGENTS.md — Tobacco Retailer Density Caps

Guidance for AI agents and LLMs working with this collection.

## Overview

Tobacco Retailer Density Caps for each planning district included in the tobacco retailing regulations. This part of the regulation prohibits new tobacco retailer permits in capped planning districts.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/tobacco_retailer_density_caps/tobacco_retailer_density_caps.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

One polygon is one planning district.

- `planningdistrict` — the district name.
- `totalretailers`, `daytimepop`, `retailersper1000dp` — the retailers, the daytime population and the retailers per thousand daytime residents.
- `maxretailers`, `remainingslots` — the cap and the slots left under it. A negative value means the district is over its cap.
- `capped`, `capped_numeric` — `Yes` and `1` for a district where the City permits no new retailers.

## Data quality & usage notes

Each district appears twice, with the same values. Use `DISTINCT` before you count or sum.

## Example queries

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT DISTINCT planningdistrict, totalretailers, maxretailers, remainingslots, capped
FROM read_parquet(getvariable('base') || '/health_human_services/tobacco_retailer_density_caps/tobacco_retailer_density_caps.parquet')
ORDER BY remainingslots;
```

## Versions

`tobacco_retailer_density_caps.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/tobacco-retailer-density-caps/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
