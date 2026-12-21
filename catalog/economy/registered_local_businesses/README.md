# City-Registered Local Businesses

The City of Philadelphia gives preference to certified local businesses through its Local Business Entity program. This dataset provides a list of currently certified local businesses registered with the City of Philadelphia.

Source: [City-Registered Local Businesses](https://opendataphilly.org/datasets/city-registered-local-businesses/) on OpenDataPhilly. OpenDataPhilly lists it under: Budget / Finance, Economy.

## Versions

- `registered_local_businesses.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `registered_local_businesses` table on the City's Carto SQL API.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. City-Registered Local Businesses. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/city-registered-local-businesses/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
