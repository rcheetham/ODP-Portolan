# AGENTS.md — Speculative Monuments for Philadelphia: 2015 Discovery Phase

Guidance for AI agents and LLMs working with this collection.

## Overview

This data describes proposals for future monuments collected from Philadelphia residents and visitors to during Monument Lab events in May 2015 and Autumn 2017. Each proposal was transcribed and analyzed by the Monument Lab team, and is identified with the location of the proposed monument.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/monument_lab_2015/monument_lab_2015.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one monument proposal from the 2015 discovery phase at City Hall. Each `type_*` and `topic_*` column is `1` when the proposal has that type or topic.

- `type_walkway` — `1` on every row that has a value. Null on most rows.
- `type_vacant_lot` — `1` on every row that has a value. Null on most rows.
- `type_tree` — `1` on every row that has a value. Null on most rows.
- `type_tag_graffiti` — `1` on every row that has a value. Null on most rows.
- `type_stumble_stone` — `1` on every row that has a value. Null on most rows.
- `type_speech` — `1` on every row that has a value. Null on most rows.
- `type_song_sound` — `1` on every row that has a value. Null on most rows.
- `type_shrine` — `1` on every row that has a value. Null on most rows.
- `type_sculpture_statue` — `1` on every row that has a value. Null on most rows.
- `type_scholarship` — `1` on every row that has a value. Null on most rows.
- `type_protest` — `1` on every row that has a value. Null on most rows.
- `type_poem` — `1` on every row that has a value. Null on most rows.
- `type_plaque` — `1` on every row that has a value. Null on most rows.
- `type_performance` — `1` on every row that has a value. Null on most rows.
- `type_park` — `1` on every row that has a value. Null on most rows.
- `type_parade` — `1` on every row that has a value. Null on most rows.
- `type_obelisk` — `1` on every row that has a value. Null on most rows.
- `type_museum` — `1` on every row that has a value. Null on most rows.
- `type_mural` — `1` on every row that has a value. Null on most rows.
- `type_mosaic` — `1` on every row that has a value. Null on most rows.
- `type_meal` — `1` on every row that has a value. Null on most rows.
- `type_interactive` — `1` on every row that has a value. Null on most rows.
- `type_historical_marker` — `1` on every row that has a value. Null on most rows.
- `type_gateway` — `1` on every row that has a value. Null on most rows.
- `type_garden` — `1` on every row that has a value. Null on most rows.
- `type_digital_project` — `1` on every row that has a value. Null on most rows.
- `type_community_resource_center` — `1` on every row that has a value. Null on most rows.
- `type_closed_school` — `1` on every row that has a value. Null on most rows.
- `type_closed_factory` — `1` on every row that has a value. Null on most rows.
- `type_celebration` — `1` on every row that has a value. Null on most rows.
- `type_bridge` — `1` on every row that has a value. Null on most rows.
- `type_book` — `1` on every row that has a value. Null on most rows.
- `type_billboard` — `1` on every row that has a value. Null on most rows.
- `type_bench` — `1` on every row that has a value. Null on most rows.
- `type_archeological_site` — `1` on every row that has a value. Null on most rows.
- `type_arch` — `1` on every row that has a value. Null on most rows.
- `topic_youth` — `1` on every row that has a value. Null on most rows.
- `topic_women` — `1` on every row that has a value. Null on most rows.
- `topic_william_penn` — `1` on every row that has a value. Null on most rows.
- `topic_water` — `1` on every row that has a value. Null on most rows.
- `topic_war` — `1` on every row that has a value. Null on most rows.
- `topic_violence` — `1` on every row that has a value. Null on most rows.
- `topic_unity` — `1` on every row that has a value. Null on most rows.
- `topic_technology` — `1` on every row that has a value. Null on most rows.
- `topic_sustainability` — `1` on every row that has a value. Null on most rows.
- `topic_street_art` — `1` on every row that has a value. Null on most rows.
- `topic_sports` — `1` on every row that has a value. Null on most rows.
- `topic_social_justice` — `1` on every row that has a value. Null on most rows.
- `topic_slavery` — `1` on every row that has a value. Null on most rows.
- `topic_sexuality` — `1` on every row that has a value. Null on most rows.
- `topic_seniors` — `1` on every row that has a value. Null on most rows.
- `topic_rocky` — `1` on every row that has a value. Null on most rows.
- `topic_religion` — `1` on every row that has a value. Null on most rows.
- `topic_public_safety` — `1` on every row that has a value. Null on most rows.
- `topic_public_health` — `1` on every row that has a value. Null on most rows.
- `topic_pretzel` — `1` on every row that has a value. Null on most rows.
- `topic_peace` — `1` on every row that has a value. Null on most rows.
- `topic_outer_space` — `1` on every row that has a value. Null on most rows.
- `topic_neighborhoods` — `1` on every row that has a value. Null on most rows.
- `topic_music` — `1` on every row that has a value. Null on most rows.
- `topic_move` — `1` on every row that has a value. Null on most rows.
- `topic_monument_lab` — `1` on every row that has a value. Null on most rows.
- `topic_mass_incarceration` — `1` on every row that has a value. Null on most rows.
- `topic_love` — `1` on every row that has a value. Null on most rows.
- `topic_liberty_bell` — `1` on every row that has a value. Null on most rows.
- `topic_justice` — `1` on every row that has a value. Null on most rows.
- `topic_indigenous_peoples` — `1` on every row that has a value. Null on most rows.
- `topic_immigration` — `1` on every row that has a value. Null on most rows.
- `topic_hunger` — `1` on every row that has a value. Null on most rows.
- `topic_homelessness` — `1` on every row that has a value. Null on most rows.
- `topic_green_space_or_nature` — `1` on every row that has a value. Null on most rows.
- `topic_gentrification` — `1` on every row that has a value. Null on most rows.
- `topic_gender` — `1` on every row that has a value. Null on most rows.
- `topic_freedom` — `1` on every row that has a value. Null on most rows.
- `topic_food` — `1` on every row that has a value. Null on most rows.
- `topic_education` — `1` on every row that has a value. Null on most rows.
- `topic_division` — `1` on every row that has a value. Null on most rows.
- `topic_diversity` — `1` on every row that has a value. Null on most rows.
- `topic_dialogue` — `1` on every row that has a value. Null on most rows.
- `topic_community` — `1` on every row that has a value. Null on most rows.
- `topic_class_economic_inequality` — `1` on every row that has a value. Null on most rows.
- `topic_civic_engagement` — `1` on every row that has a value. Null on most rows.
- `topic_city_infrastructure_transportation` — `1` on every row that has a value. Null on most rows.
- `topic_cheese_steak` — `1` on every row that has a value. Null on most rows.
- `topic_celebration` — `1` on every row that has a value. Null on most rows.
- `topic_ben_franklin` — `1` on every row that has a value. Null on most rows.
- `topic_art_and_culture` — `1` on every row that has a value. Null on most rows.
- `topic_addiction` — `1` on every row that has a value. Null on most rows.
- `zip` — such as `19130` or `19104`. Null on some rows.
- `type_vista` — such as `1`. Null on some rows.
- `type_street` — one value on every row. Null on some rows.
- `type_projection` — such as `1`. Null on some rows.
- `type_playground` — one value on every row. Null on some rows.
- `type_other_no_form` — such as `1`. Null on some rows.
- `type_memorial` — such as `1`. Null on some rows.
- `type_image` — such as `1`. Null on some rows.
- `type_film` — such as `1`. Null on some rows.
- `type_bikepath` — Null on some rows.
- `transcript` — such as `Freedom of expression`. Null on some rows.
- `topic_wawa` — such as `1`. Null on some rows.
- `topic_race_ethnicity` — such as `1`. Null on some rows.
- `topic_post_industrial` — such as `1` or `trie`. Null on some rows.
- `name` — such as `Brotherly Love`. Null on some rows.
- `age` — such as `17` or `16`. Null on some rows.
- `address` — such as `City Hall` or `City Hall Courtyard`. Null on some rows.
- `mlab_id` — such as `52`, `535` or `649`. Null on some rows.
- `form_image_b` — Null on some rows.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.
Some rows have no geometry.

25 rows have no geometry.

## Example queries

Rows per `type_vista`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "type_vista", count(*) AS n
FROM read_parquet(getvariable('base') || '/arts_culture_history/monument_lab_2015/monument_lab_2015.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/arts_culture_history/monument_lab_2015/monument_lab_2015.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`monument_lab_2015.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/speculative-monuments-for-philadelphia/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
