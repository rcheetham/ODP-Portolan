# AGENTS.md — 2015 Parking Meter & Kiosk Inventory

Guidance for AI agents and LLMs working with this collection.

## Overview

Raw data dump from the PPA including meter/kiosk manufacturer and model, as well as status.

## Accessing the data

```sql
INSTALL httpfs; LOAD httpfs;

SELECT * FROM read_parquet(
  'https://data.source.coop/opendataphilly/odp-portolan/transportation/parking_meter_and_kiosk_inventory/parking_meter_and_kiosk_inventory.parquet'
) LIMIT 5;
```

This is a table without geometry.

## Schema & field notes

Each row is one parking meter or kiosk of the Philadelphia Parking Authority in 2015. `block_limits`, `street` and `side` place it. The source table has no geometry, so this mirror has none.

The City's definition of each column is its `description` in `table:columns` in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).

- `meter_number` — such as `3427056`, `36F006` or `36F008`.
- `block_limits` — such as `100`, `101` or `200`.
- `street` — such as `WALNUT ST`, `CHESTNUT` or `N BROAD`.
- `side` — such as `S`, `W` or `E`.
- `district` — such as `64`, `44` or `91`.
- `manufacturer` — such as `D-E`, `METRIC` or `D`. `D-E` is most rows.
- `model` — such as `80`, `P&D` or `PBS`. `80` is most rows.
- `rate` — such as `$1.00`, `$2.00` or `$1.50`.
- `from_day` — such as `MON`, `SUN` or `SAT`. `MON` is most rows.
- `to_day` — such as `SAT`, `FRI` or `SUN`. `SAT` is most rows.
- `from_time` — such as `0800A`, `0900A` or `0930A`. `0800A` is most rows.
- `to_time` — such as `0600P`, `0800P` or `1000P`.
- `limit_hr` — such as `2`, `3` or `4`. `2` is most rows. Null on some rows.
- `limit_min` — one of `30` or `20`. `30` is most rows. Null on most rows.
- `timer` — such as `2HR-MC`, `2HR` or `3HR`.
- `status` — such as `I`, `R` or `B`. `I` is most rows.
- `installed` — such as `01/01/1960`, `01/01/1982` or `08/01/1982`.
- `maintenance_route` — such as `2-SEQ`, `3-UCY` or `1-NWQ`.
- `cartodb_id` — row ids from the source. They are not stable across versions.

## Data quality & usage notes

The table has no geometry.

## Example queries

Rows per `timer`:

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;
SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';

SELECT "timer", count(*) AS n
FROM read_parquet(getvariable('base') || '/transportation/parking_meter_and_kiosk_inventory/parking_meter_and_kiosk_inventory.parquet')
GROUP BY 1 ORDER BY 2 DESC;
```

## Versions

`parking_meter_and_kiosk_inventory.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/parking-meter-kiosk-inventory/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
