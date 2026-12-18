# Neighborhood Funding Stream Program

This data reflects the businesses that received grant funding through the Neighborhood Funding Stream Program. The program is administered and funded by the Philadelphia Department of Commerce to support businesses.

Source: [Neighborhood Funding Stream Program](https://opendataphilly.org/datasets/neighborhood-dunding-atream-program/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Environment.

## Versions

- `neighborhood_funding_stream.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the neighborhood_funding_stream_program ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Neighborhood Funding Stream Program. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/neighborhood-dunding-atream-program/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
