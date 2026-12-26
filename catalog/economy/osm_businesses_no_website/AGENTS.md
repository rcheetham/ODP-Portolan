# AGENTS.md — OpenStreetMap Businesses with No Website

Guidance for AI agents and LLMs working with this collection.

## Overview

Named businesses mapped by OpenStreetMap volunteers inside the Philadelphia city boundary that have no website in OpenStreetMap. Get A List Of builds the list from OpenStreetMap.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/economy/osm_businesses_no_website/osm_businesses_no_website.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Get A List Of builds the list from OpenStreetMap and publishes no field
definitions. Each note is measured from the file.

- `category` — the kind of business, such as `Restaurants` or `Hair salons`.
- `osm_url` — the OpenStreetMap object. One object, `Vault + Vine`, is on two
  rows, as `Cafes` and as `Florists`. Join to
  [osm_restaurants](../osm_restaurants/AGENTS.md) on `osm_url`.
- `name`, `street_address`, `postcode`, `nearest_area` — the name and the
  address, and a nearby neighborhood name.
- `website_listed`, `website_is_social_page` — both are `yes` on the same rows,
  where the only web address is a social page. `social_page` holds that
  address.
- `phone`, `phone_listed`, `opening_hours_listed` — as entered in
  OpenStreetMap.
- `record_last_edited` — the month of the last OpenStreetMap edit, as
  `YYYY-MM` text.

## Data quality & usage notes

- OpenStreetMap volunteers map these places. A business on this list can have
  a website that nobody has added to OpenStreetMap.

## Example queries

Businesses per category:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "category", count(*) AS n
FROM read_parquet(getvariable('base') || '/economy/osm_businesses_no_website/osm_businesses_no_website.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The restaurants on this list, with their cuisine:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT b."name", r."detail", b."nearest_area"
FROM read_parquet(getvariable('base') || '/economy/osm_businesses_no_website/osm_businesses_no_website.parquet') b
JOIN read_parquet(getvariable('base') || '/economy/osm_restaurants/osm_restaurants.parquet') r USING ("osm_url");
```

## Versions

`osm_businesses_no_website.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is every four weeks ([source](https://opendataphilly.org/datasets/osm-business-lists/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
