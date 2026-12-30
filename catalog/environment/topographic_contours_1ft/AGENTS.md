# AGENTS.md — Topographic Contours - 1 ft

Guidance for AI agents and LLMs working with this collection.

## Overview

Lines of equal ground elevation in Philadelphia, 1 foot apart, one file per survey year: 2015, 2022 and 2025. The lines come from LiDAR.

## Accessing the data

There is one GeoParquet file per survey year, at `year=<YYYY>/topographic_contours_1ft.parquet`.
Every file has the same columns. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/topographic_contours_1ft/year=2025/topographic_contours_1ft.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/environment/topographic_contours_1ft/year=*/topographic_contours_1ft.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a
column in the file. A filter on `year` reads only the files that it needs.
The vector tiles show the newest year only.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one contour line. The City's [metadata catalog](https://metadata.phila.gov/#home/datasetdetails/5696bec037a762966e837b49/) defines a few of the
columns, and `table:columns` in `collection.json` repeats those definitions.

The catalog also has contours [2 feet apart](../topographic_contours_2ft/AGENTS.md) and [10 feet apart](../topographic_contours_10ft/AGENTS.md).

- `ELEVATION` — the elevation of the line in feet. It has a value in every row.
- `INDEX10FT`, `INDEX20FT`, `INDEX50FT` — `1` if the elevation is a multiple of 10, 20 or 50 feet. Only in `2015`.
- `ID` — an id from the source, only in `2015`. It is not unique.
- `Ftype` — `INDEX` or `INTERMEDIATE`, only in `2022`. `LAYER` — `Index` or `Inter`, only in `2025`.
  In both, each index line is at a multiple of 5 feet.
- `SHAPE_Length` — the length in feet, from the source. Null in `2025`.

## Data quality & usage notes

- A few lines of `2022` have no length in the source. The refresh writes them as points.
- The files cover an area larger than the city, and the area is not the same in every year.
- The files are large. Filter on the `bbox` column first, as the queries below do. A reader then skips the parts of the file outside the box.
- The source has the `2015` and `2025` lines in map tiles, so a line stops at the edge of a tile.

## Example queries

The contour lines in a box around Valley Green in the Wissahickon Valley, by elevation:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT ELEVATION, count(*) AS lines
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/environment/topographic_contours_1ft/year=2025/topographic_contours_1ft.parquet')
WHERE bbox.xmin <= -75.2110 AND bbox.xmax >= -75.2230
  AND bbox.ymin <= 40.0560 AND bbox.ymax >= 40.0430
  AND ST_Intersects(geometry, ST_MakeEnvelope(-75.2230, 40.0430, -75.2110, 40.0560))
GROUP BY ELEVATION ORDER BY ELEVATION;
```

The same box in 2015, with only the lines at every fifth foot:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT ELEVATION, count(*) AS lines
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/environment/topographic_contours_1ft/year=2015/topographic_contours_1ft.parquet')
WHERE ELEVATION % 5 = 0
  AND bbox.xmin <= -75.2110 AND bbox.xmax >= -75.2230
  AND bbox.ymin <= 40.0560 AND bbox.ymax >= 40.0430
GROUP BY ELEVATION ORDER BY ELEVATION;
```

## Versions

Each survey year is versioned on its own. A refresh reads a year again only
when its source file changed, and keeps the outgoing file of that year at
`versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `topographic_contours_1ft-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/topographic-contours/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
