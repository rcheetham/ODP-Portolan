# Outdoor Advertising

Locational and relevant attribute data pertaining to billboard and outdoor advertising locations throughout the City of Philadelphia.

Source: [Outdoor Advertising](https://opendataphilly.org/datasets/outdoor-advertising/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Environment.

## Versions

- `li_outdoor_advertising.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the LI_OUTDOOR_ADVERTISING ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Outdoor Advertising. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/outdoor-advertising/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
