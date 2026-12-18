# Street Place Names

A listing of "places" and their corresponding addresses to be used for geocoding.

Source: [Street Place Names](https://opendataphilly.org/datasets/street-place-names/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Real Estate / Land Records, Transportation.

## Versions

- `street_place_names.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the place_names ArcGIS table.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Street Place Names. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/street-place-names/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
