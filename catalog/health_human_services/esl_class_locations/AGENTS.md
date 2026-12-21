# AGENTS.md — Philadelphia ESL (English as a Second Language) Class Locations

Guidance for AI agents and LLMs working with this collection.

## Overview

Location of English as a Second Language (ESL) classes in Philadelphia. To find the best site to visit for ESL classes, or to enroll in training for volunteers to become an ESL tutor, please contact the Office of Adult Education at 215-686-5250.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/esl_class_locations/esl_class_locations.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one place that offers English as a Second Language classes. `lat` and `lon` repeat the point.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `provider` — such as `IHM Center for Literacy, West`, `African Family Health Organization` or `Aquinas Center`.
- `address_1` — such as `929 South Farragut Street`, `100  S. Broad st. (Multiple Locations)` or `100 S Broad St`.
- `address_2` — such as `4th Floor`.
- `zip_code` — from `19102` to `19149`.
- `lat` — from `39.9232` to `40.0922`.
- `lon` — from `-75.2456` to `-75.0115`.
- `partner_status` — one of `P` or `N`. `P` is most rows.
- `website` — such as `N/A`.
- `city`, `state` — each holds one value on every row, so they carry no information.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.

## Example queries

Rows per `address_2`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "address_2", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/esl_class_locations/esl_class_locations.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/esl_class_locations/esl_class_locations.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`esl_class_locations.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-esl-english-as-a-second-language-class-locations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
