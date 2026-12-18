# Vending Prohibition Exceptions

A layer providing exceptions to the vending prohibition streets layer as indicated by the City of Philadelphia's legislative process. Features represent streets or intersections whereby the City has made exceptions to certain or all vending restrictions.

Source: [Vending Prohibition Exceptions](https://opendataphilly.org/datasets/vending-prohibition-exceptions/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Environment, Food, Planning / Zoning.

## Versions

- `vending_prohibition_exceptions.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Vending_Prohibition_Exceptions ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Vending Prohibition Exceptions. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/vending-prohibition-exceptions/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
