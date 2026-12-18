# Special Vending Districts

Districts with special sidewalk vending rules under Chapter 9 of The Philadelphia Code: Sidewalk Vendors in Center City, and Sidewalk Vendors in Neighborhood Business Districts.

Source: [Special Vending Districts](https://opendataphilly.org/datasets/special-vending-districts/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Economy, Environment, Food, Planning / Zoning.

## Versions

- `vending_special_districts.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Vending_Special_Districts ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Special Vending Districts. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/special-vending-districts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
