# Condom Distribution Sites

Street location and hours of stores and organizations that distribute PDPH Freedom Condom-branded condoms.

Source: [Condom Distribution Sites](https://opendataphilly.org/datasets/condom-distribution-sites/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `condom_distribution_sites.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Condom_distribution_sites ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Condom Distribution Sites. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/condom-distribution-sites/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
