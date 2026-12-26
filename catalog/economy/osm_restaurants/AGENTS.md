# AGENTS.md — OpenStreetMap Restaurants

Guidance for AI agents and LLMs working with this collection.

## Overview

Restaurants mapped by OpenStreetMap volunteers inside the Philadelphia city boundary. Get A List Of builds the list from OpenStreetMap.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/osm_restaurants/osm_restaurants.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Get A List Of builds the list from OpenStreetMap and publishes no field
definitions. Each note is measured from the file.

- `osm_url` — the OpenStreetMap object, a `node` or a `way`. Unique on every
  row. Use it to join this list to
  [osm_businesses_no_website](../osm_businesses_no_website/AGENTS.md).
- `name`, `brand` — the name, and the brand of a chain where OpenStreetMap
  records one.
- `street_address`, `postcode`, `nearest_area` — the address, and a nearby
  neighborhood name, such as `Chinatown`.
- `website`, `phone` — as entered in OpenStreetMap. The formats vary.
- `website_listed`, `phone_listed`, `email_listed`, `opening_hours_listed`,
  `social_listed`, `chain`, `known_venue`, `website_is_social_page` — `yes` or
  null. `website_listed` is `yes` on the rows with a `website`, except one.
- `detail` — the cuisine, such as `Pizza` or `Chinese`. Null on some rows.
- `record_last_edited` — the month of the last OpenStreetMap edit, as
  `YYYY-MM` text.
- `not_edited_in_4_years` — `yes` on every row whose last edit is in November
  2022 or earlier.

## Data quality & usage notes

- OpenStreetMap volunteers map these places. The list is not a register of
  licensed food businesses. Use the City's business licenses for that.
- Most restaurants without a `website` are also in
  [osm_businesses_no_website](../osm_businesses_no_website/AGENTS.md). Join on
  `osm_url`. The two lists do not agree on every row.

## Example queries

Restaurants per cuisine:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "detail", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/osm_restaurants/osm_restaurants.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The restaurants in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "name", "detail", "street_address"
FROM read_parquet(getvariable('base') || '/economy/osm_restaurants/osm_restaurants.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`osm_restaurants.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is every four weeks ([source](https://opendataphilly.org/datasets/osm-business-lists/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
