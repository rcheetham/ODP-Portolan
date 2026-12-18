# Community Compost Network Site

Community compost network sites located throughout the City of Philadelphia.

Source: [Community Compost Network Site](https://opendataphilly.org/datasets/community-compost-network-site/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Food.

## Versions

- `community_compost_sites.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Community_Compost_Network_Site ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Community Compost Network Site. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/community-compost-network-site/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
