# AGENTS.md — PA Drain Pipes

Guidance for AI agents and LLMs working with this collection.

## Overview

Locations and attributes of drainage pipe structures that intersect with a state route.

## Accessing the data

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/environment/pa_drain_pipes/pa_drain_pipes.parquet'
) LIMIT 5;
```

Coordinates are longitude and latitude in CRS84 (WGS 84). DuckDB reads
`geometry` natively, so do not wrap it in `ST_GeomFromWKB`.

## Schema & field notes

The layer covers all of Pennsylvania. The definitions are quoted from
PennDOT's [RMSPIPE data dictionary](https://www.pasda.psu.edu/download/padot/DataDictionary/RMSPIP_Data_Dictionary.pdf).
The PASDA metadata record defines no attribute.

- `CTY_CODE` — "County code". The codes run from `01` (Adams) to `67`, in
  alphabetical order. Philadelphia is `67`.
- `DISTRICT_N` — the PennDOT engineering district number (`DISTRICT_NO` in the
  dictionary). Philadelphia is in district `06`.
- `ST_RT_NO` — "State route number".
- `SEG_NO` — "Segment number" of the state route.
- `OFFSET_BGN`, `OFFSET_END` — the offset in feet at the start and the end of
  the attribute, from the start of the segment.
- `SEG_PT_BGN`, `SEG_PT_END` — "Concatenated SEG_BGN + OFFSET_BGN". On every row,
  `SEG_PT_BGN` equals `SEG_NO` followed by `OFFSET_BGN` padded to four digits.
- `DRAIN_SIDE` — "Left or right side of the road where the drain pipe lies".
  The data holds `L`, `R` and `C`. The dictionary does not define `C`.
- `SIDE_IND` — "Right/left side indicator": `1` is "RIGHT SIDE / EVEN-NUMBERED"
  and `2` is "LEFT SIDE / ODD-NUMBERED".
- `SEQ_NO` — `1`, `2` or `3`. `1` is most rows. The dictionary gives no
  definition.
- `NLF_ID` — "Network linear feature identifier".
- `NLF_CNTL` — "Distance in feet from start of NLF to the attribute location".
- `CUM_OFFSET` — "Total distance in feet from the beginning of the route in
  the county to the point of the attribute record".
- `JURIS` — "Jurisdiction or road ownership". Every row is `1`, which the
  dictionary translates as "STATE".
- `OWNER` — "Ownership of a stormwater facility": `0` is "Non-PennDOT owned"
  and `1` is "PennDOT owned". Most rows hold a single space.
- `DRAN_SWTH_` — "Survey status of the stormwater facility" (`DRAN_SWTH_LVL`):
  `0` "Surveyed", `1` "Intentionally not Surveyed", `2` "No drainage for
  segment", `3` "Missing data - Needs Surveyed".
- `REPAIR_IND`, `REPLACE_IN`, `FLUSH_IND`, `RELINE_IND` — whether the facility
  needs to be repaired, replaced, flushed or relined. The dictionary gives `X`
  for "needs" and `O` for "needs, but also requires higher treatment". A
  single space means no flag.
- `RECORD_UPD` — "Date the record was last updated", as `YYYYMMDD` text.
- `PIPE_ID`, `GPID` — unique on every row.
- `GIS_UPDATE`, `GIS_GEOMET` — timestamps of the GIS record.
- `JURIS`, `MAPID`, `MSLINK` — each holds one value on every row.
- `Shape` — null on every row. Use `geometry`.
- `OBJECTID` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

- The geometry is a point for each pipe. Some rows have an empty geometry.
- The dictionary lists the style, material, size and condition of each pipe.
  The PASDA service does not publish those columns, so this file does not
  have them.
- PennDOT describes the layer as "drainage pipe structures that intersect
  with a state route". City and private drainage is not in it.

## Example queries

The pipes in Philadelphia that need a repair or a replacement, by state route:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "ST_RT_NO", count(*) AS pipes
FROM read_parquet(getvariable('base') || '/environment/pa_drain_pipes/pa_drain_pipes.parquet')
WHERE "CTY_CODE" = '67' AND ("REPAIR_IND" <> ' ' OR "REPLACE_IN" <> ' ')
GROUP BY 1 ORDER BY 2 DESC;
```

The survey status of the pipes in Philadelphia:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "DRAN_SWTH_", count(*) AS pipes
FROM read_parquet(getvariable('base') || '/environment/pa_drain_pipes/pa_drain_pipes.parquet')
WHERE "CTY_CODE" = '67'
GROUP BY 1 ORDER BY 1;
```

## Versions

`pa_drain_pipes.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/pa-dot-drain-pipes/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
