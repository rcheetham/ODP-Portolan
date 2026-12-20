# AGENTS.md — Vehicle & Pedestrian Investigations

Guidance for AI agents and LLMs working with this collection.

## Overview

Police investigations of pedestrians and vehicles from the Philadelphia Police Department. Provides details related to the location of the investigation, type of investigation, demographics of the individual investigated, and the actions taken.

## Accessing the data

The rows are split into one GeoParquet file per year of `datetimeoccur`, at
`year=<YYYY>/ppd_car_ped_stops.parquet`. Read one year over HTTPS:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=2025/ppd_car_ped_stops.parquet'
) LIMIT 5;
```

Read every year at once through Source Cooperative's S3 endpoint. HTTPS
cannot list files, so a glob needs S3. No credentials are needed.

```sql
INSTALL httpfs; LOAD httpfs;
CREATE SECRET sourcecoop (TYPE s3, ENDPOINT 'data.source.coop', URL_STYLE 'path',
                          REGION 'us-west-2', KEY_ID '', SECRET '');

SELECT year, count(*) AS n
FROM read_parquet('s3://opendataphilly/odp-portolan/public_safety/ppd_car_ped_stops/year=*/ppd_car_ped_stops.parquet', hive_partitioning = true)
GROUP BY year ORDER BY year;
```

`year` comes from the directory name, not from a column in the file. A filter
on `year` reads only the files of that year. Rows without a `datetimeoccur`,
or with one more than a month ahead, have a null `year`. The date in the row stays as
the source gives it.

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `datetimeoccur` — the date and time of the stop. It sets the year file.
- `stopcode`, `stoptype` — the stop type as a code and as a name, `pedestrian` or `vehicle`. The `stopcode` description in `collection.json` gives the codes. Vehicle stops are most of the rows.
- `districtoccur`, `psa` — the police district and Police Service Area, as text. `assigned_unit` — the unit of the officer, such as `12TH DISTRICT` or `HIGHWAY PATROL`.
- `location` — the place, generalized to the hundred block. It is free text, and some rows read `Address Unavailable`.
- `gender`, `race`, `age` — the person stopped. `race` also carries Latino ethnicity, such as `White - Latino`. `age` runs from `0` to above `100`, so filter implausible values.
- `individual_frisked`, `individual_searched`, `individual_arrested`, `individual_contraband` and the four `vehicle_*` flags — `0` or `1`. `individual_contraband_list`, `vehicle_contraband_list` — such as `Firearm(s)` or `Narcotic(s)`, and null when nothing was found.
- `mvc_code`, `mvc_reason` — the moving violation, such as `3112(a)(3)(i)` with `Disregard Red Signal`. `NA` and `Other` are common. `mvc_code_sec`, `mvc_code_sec_reason` — null on every 2025 row.
- `ticket_issued` — `0` or `1`.
- `vehicle_year`, `vehicle_make`, `vehicle_model` — null on pedestrian stops. The make has several spellings, such as `HONDA` and `Honda`. `vehicle_year` holds `0` and `9999` on some rows.
- `point_x`, `point_y` — longitude and latitude. They repeat the geometry.
- `gdb_geomattr_data` — null on every row. `cartodb_id`, `objectid` — row ids from the Carto table. They are not stable across versions.

## Data quality & usage notes

A year file holds one calendar year in UTC, not in Philadelphia time. So the 2025 file starts with stops from the evening of 31 December 2024, local time. Filter on `datetimeoccur` itself when the local day matters.

The year files run from 2014. The number of stops per year falls sharply after 2019.

In 2025, about one row in twenty-five has the point `-80.5023683, 42.2243283`, which is near Erie, not in Philadelphia. It is a placeholder, not a location. About one row in ten has no geometry. Clip to the city before you map or count by area.

## Example queries

Stops, frisks and arrests per stop type in 2025:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT stoptype, count(*) AS stops,
       sum(individual_frisked) AS frisked,
       sum(individual_arrested) AS arrested
FROM read_parquet(getvariable('base') || '/public_safety/ppd_car_ped_stops/year=2025/ppd_car_ped_stops.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

Stops per police district in 2025, without the placeholder point:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT districtoccur, count(*) AS stops
FROM read_parquet(getvariable('base') || '/public_safety/ppd_car_ped_stops/year=2025/ppd_car_ped_stops.parquet')
WHERE geometry IS NOT NULL AND ST_X(geometry) > -76
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

Each year is versioned on its own. A refresh extracts a year again only when
its row count or edit time changed, and keeps the outgoing file of that year
at `versions/<YYYY>/<version>.parquet`. `collection.json` lists each year as an
asset named `ppd_car_ped_stops-<YYYY>`, and each earlier file as an `archive` asset.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/vehicle-pedestrian-investigations/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
