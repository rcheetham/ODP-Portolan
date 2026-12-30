# AGENTS.md — Topographic Contours - 2 ft

Guidance for AI agents and LLMs working with this collection.

## Overview

Lines of equal ground elevation in Philadelphia, 2 feet apart, one file per survey year: 2004, 2015 and 2018. The 2004 lines come from aerial photographs, and the 2015 and 2018 lines come from LiDAR. Most of the lines inside the city in the 2004 file date from 1996.

## Accessing the data

There is one GeoParquet file per survey year, at `year=<YYYY>/topographic_contours_2ft.parquet`.
Every file has the same columns. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/topographic_contours_2ft/year=2018/topographic_contours_2ft.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/environment/topographic_contours_2ft/year=*/topographic_contours_2ft.parquet', hive_partitioning = true)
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

The catalog also has contours [1 foot apart](../topographic_contours_1ft/AGENTS.md) and [10 feet apart](../topographic_contours_10ft/AGENTS.md).

- `ELEVATION` — the elevation of the line in feet. It has a value in every row.
- `INDEX10FT`, `INDEX20FT`, `INDEX50FT` — `1` if the elevation is a multiple of 10, 20 or 50 feet. Only in `2015` and `2018`.
- `ID` — an id from the source, only in `2015` and `2018`. It is not unique.
- `SHAPE_Length` — the length in feet, from the source. Null in `2004`.
- `FCODE` — the kind of line, only in `2004`. The City lists the codes as: "Index 2300 Hidden 2301 Intermediate 2310 Hidden 2311 Depression Index 2320 Hidden 2321 Depression Intermediate 2330 Hidden 2331 Obscured Index 2340 Hidden 2341 Obscured Intermediate 2350 Hidden 2351 Obscured Depression 2360 Hidden 2361 Obscured Depression Intermediate 2370 Hidden 2371 Index on Bridge 2305 Intermediate on Bridge 2315 Update Boundary 2390".
- `SOURCE`, `DATE_UPDAT` — the contractor that captured the line and the year of the capture, only in `2004`.
- `LENGTH`, `LEN` — the length in feet, only in `2004`.
- `FNODE_`, `TNODE_`, `LPOLY_`, `RPOLY_` — ids that ArcInfo made. They have no meaning outside the source file.
- `BRIDGE_ID` — a bridge number on a few lines, only in `2004`. The City does not define it.

## Data quality & usage notes

- The `2004` file is an update of the 1996 survey. Its lines inside the city mostly have
  `DATE_UPDAT` `1996`. The lines from 2004 are mostly outside the city. Do not use the file alone
  to show a change between 1996 and 2004.
- The heights of the old and new years can have different zero points. The [metadata of the 2004 file](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PhiladelphiaContours10ft200712.xml)
  names the Philadelphia Vertical Datum. The source files of `2015` and `2018` name NAVD88. Do not
  subtract one from the other without a datum correction.
- A few lines of `2004` have an odd elevation. The collection keeps them as the source has them.
- The `2015` lines come from the City's 1-foot file for 2015. The refresh keeps the lines with an
  even elevation. PASDA also has a 2-foot shapefile for 2015, but it is cut off at the size limit
  of the format, and many of its lines have no geometry. Its table lists the same lines.
- The source has the `2015` lines in map tiles, so a line stops at the edge of a tile.
- The files cover an area larger than the city, and the area is not the same in every year.
- The files are large. Filter on the `bbox` column first, as the queries below do. A reader then skips the parts of the file outside the box.

## Example queries

The contour lines in a box around Valley Green in the Wissahickon Valley, by elevation:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT ELEVATION, count(*) AS lines
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/environment/topographic_contours_2ft/year=2018/topographic_contours_2ft.parquet')
WHERE bbox.xmin <= -75.2110 AND bbox.xmax >= -75.2230
  AND bbox.ymin <= 40.0560 AND bbox.ymax >= 40.0430
  AND ST_Intersects(geometry, ST_MakeEnvelope(-75.2230, 40.0430, -75.2110, 40.0560))
GROUP BY ELEVATION ORDER BY ELEVATION;
```

The lines of the 2004 file by capture year and contractor:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT DATE_UPDAT, SOURCE, count(*) AS lines
FROM read_parquet('https://data.source.coop/opendataphilly/odp-portolan/environment/topographic_contours_2ft/year=2004/topographic_contours_2ft.parquet')
GROUP BY ALL ORDER BY DATE_UPDAT;
```

## Versions

Each survey year is versioned on its own. A refresh reads a year again only
when its source file changed, and keeps the outgoing file of that year at
`versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `topographic_contours_2ft-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/topographic-contours/)). The catalog
checks the source daily and records a new version at most every 30 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
