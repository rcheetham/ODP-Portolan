# Active Residential Parking Permits by District

The number of active residential parking permits in each residential permit parking district.

Source: [Active Residential Parking Permits by District](https://opendataphilly.org/datasets/active-residential-parking-permits-by-district/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `residential_parking_permits_by_district.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `active_residential_parking_permits_by_district` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Active Residential Parking Permits by District. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/active-residential-parking-permits-by-district/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
