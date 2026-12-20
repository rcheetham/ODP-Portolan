# AGENTS.md — PA Psychiatric Residential Treatment Facilities

Guidance for AI agents and LLMs working with this collection.

## Overview

The PA Psychiatric Residential Treatment Facilities dataset includes facilities that provide out-of-home psychiatric care to children, adolescents, and young adults in a non-hospital, highly structured setting. When possible, efforts were made to confirm the rooftop location of each psychiatric residential treatment facility.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/health_human_services/pa_psychiatric_residential_treatment/pa_psychiatric_residential_treatment.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one licensed facility in Pennsylvania, from the Department of Health or the Department of Human Services. The source is a shapefile, so some column names are cut to ten characters.

- `ID_NUMBER` — unique on every row, such as `10040601`.
- `LONGITUDE` — from `-80.1707` to `41.9747`.
- `LATITUDE` — from `-78.6157` to `42.1616`.
- `NAME` — unique on every row.
- `ADDRESS` — such as `815 ORPHANAGE ROAD`, `5300 KIDSPEACE DRIVE` or `2445 WEST 34TH STREET`.
- `CITY` — such as `WEST CHESTER`, `ERIE` or `LITTLESTOWN`.
- `ZIP_CODE` — from `15017` to `19601`.
- `COUNTY` — such as `CHESTER`, `ERIE` or `ADAMS`.
- `TELEPHONE` — such as `(717)359-7148` or `(215)345-0444`.
- `CERTAINTY`, `STATE` — each holds one value on every row, so they carry no information.
- `FID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is point.
Some rows have no geometry.

The rows cover the whole of Pennsylvania. Filter on `COUNTY` or on the geometry to keep Philadelphia.

On a few rows `LONGITUDE` holds the latitude and `LATITUDE` the longitude. The geometry is correct on those rows. Use the geometry, not the two columns.

## Example queries

Rows per `COUNTY`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "COUNTY", count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_psychiatric_residential_treatment/pa_psychiatric_residential_treatment.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features in a box of about one kilometre around City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT count(*) AS n
FROM read_parquet(getvariable('base') || '/health_human_services/pa_psychiatric_residential_treatment/pa_psychiatric_residential_treatment.parquet')
WHERE ST_Intersects(geometry, ST_MakeEnvelope(-75.1695, 39.9481, -75.1577, 39.9571));
```

## Versions

`pa_psychiatric_residential_treatment.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-doh-psychiatric-residential-treatment-facilities/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
