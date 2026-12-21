# 2015 Parking Meter & Kiosk Inventory

Raw data dump from the PPA including meter/kiosk manufacturer and model, as well as status.

Source: [2015 Parking Meter & Kiosk Inventory](https://opendataphilly.org/datasets/parking-meter-kiosk-inventory/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning.

## Versions

- `parking_meter_and_kiosk_inventory.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `parking_meter_and_kiosk_inventory` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. 2015 Parking Meter & Kiosk Inventory. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/parking-meter-kiosk-inventory/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
