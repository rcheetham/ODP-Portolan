# Water Inlets

This point layer contains all the wastewater and stormwater inlets in Philadelphia with latitude and longitude coordinates.

Source: [Water Inlets](https://opendataphilly.org/datasets/pwd-water-inlets/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `pwd_inlets.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `inlets` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Water Inlets. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-water-inlets/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
