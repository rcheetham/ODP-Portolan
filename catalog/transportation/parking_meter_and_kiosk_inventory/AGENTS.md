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

## Versions

`parking_meter_and_kiosk_inventory.parquet` is always the current extract. Each earlier extract stays at
`versions/<version>.parquet` and never changes. `collection.json` lists every
version, with its checksum and the date the publisher last edited the rows.
The update frequency is not stated ([source](https://opendataphilly.org/datasets/parking-meter-kiosk-inventory/)). The catalog
checks the source daily and records a new version at most every 7 days,
and only when the rows changed. See "Versions" in the [catalog guide](../../AGENTS.md).
