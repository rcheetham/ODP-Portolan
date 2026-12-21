# Fatal Crashes

This data set shows all fatal crashes and their investigative outcomes from PPD's Accident Investigation Unit (AID) from 1/1/19 to the present. The whole dataset gets refreshed nightly.

Source: [Fatal Crashes](https://opendataphilly.org/datasets/fatal-crashes/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation, Health / Human Services.

## Versions

- `fatal_crashes.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `fatal_crashes` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Fatal Crashes. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/fatal-crashes/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
