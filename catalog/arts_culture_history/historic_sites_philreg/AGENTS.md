# AGENTS.md — Philadelphia Registered Historic Properties

Guidance for AI agents and LLMs working with this collection.

## Overview

Historic sites listed on the Philadelphia Register of Historic Places. Data was updated by the Philadelphia City Planning Commission in July 2017.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/arts_culture_history/historic_sites_philreg/historic_sites_philreg.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

Each row is one property on the Philadelphia Register of Historic Places. `loc` is the address. `district` is the code of the historic district that holds the property, when there is one. The designation dates are text in several formats.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `loc` — such as `2018-32 Walnut St`, `224-30 W Rittenhouse Sq` or `604-36 S Washington Sq`.
- `district` — such as `RF` or `SH`.
- `idesigdate1` — such as `6/26/1956` or `12/31/1984`.
- `idesigdate2` — such as `31-Dec-84` or `31-May-66`.
- `ddesigdate` — such as `2/8/1995` or `3/10/1999`.
- `intdesigdate` — such as `1/1/3000` or `401769`.
- `cartodb_id`, `objectid` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The geometry is polygon or multipolygon.

`intdesigdate` holds `1/1/3000` on one row, a placeholder for no date.

## Example queries

Rows per `intdesigdate`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "intdesigdate", count(*) AS n
FROM read_parquet(getvariable('base') || '/arts_culture_history/historic_sites_philreg/historic_sites_philreg.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

The features that cover City Hall:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "loc", "district", "idesigdate1", "idesigdate2", "ddesigdate"
FROM read_parquet(getvariable('base') || '/arts_culture_history/historic_sites_philreg/historic_sites_philreg.parquet')
WHERE ST_Contains(geometry, ST_Point(-75.1636, 39.9526));
```

## Versions

`historic_sites_philreg.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/philadelphia-registered-historic-properties/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
