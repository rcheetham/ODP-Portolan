# Neighborhood Resources

Dataset with the contact information for Housing Counseling Agencies, Neighborhood Advisory Committees, and Neighborhood Energy Centers. .

Source: [Neighborhood Resources](https://opendataphilly.org/datasets/neighborhood-resources/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services, Planning / Zoning.

## Versions

- `neighborhood_resources.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the NeighborhoodResources ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Neighborhood Resources. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/neighborhood-resources/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
