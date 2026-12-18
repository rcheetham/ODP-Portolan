# Vending Regulations

This dataset shows areas where vending activity is regulated by Chapter 9 of the Philadelphia Code: Street Vendors, Sidewalk Vendors in Center City, Sidewalk Sales, and Sidewalk Vendors in Neighborhood Business Districts. These regulations include information regarding the locations of vending prohibitions, exceptions to vending prohibitions, and neighborhood business districts (AKA special vending districts).

Source: [Vending Regulations](https://opendataphilly.org/datasets/vending-regulations/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Economy, Environment, Food, Planning / Zoning.

## Versions

- `vending_regulations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the vending_regulations ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Vending Regulations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/vending-regulations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
