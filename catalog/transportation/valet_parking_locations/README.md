# ARCHIVED: Valet Parking Locations

Data is from 2015 and does not currently receive any updates.

Source: [ARCHIVED: Valet Parking Locations](https://opendataphilly.org/datasets/archived-valet-parking-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `valet_parking_locations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `valet_parking_locations` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. ARCHIVED: Valet Parking Locations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/archived-valet-parking-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
