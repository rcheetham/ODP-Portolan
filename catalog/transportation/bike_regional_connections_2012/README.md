# Bike Network Supporting Datasets: Regional Connections (2012)

The Streets Department combined data from several City departments as supporting data for bike network routing. The source calls it experimental and a work in progress.

Source: [Bike Network Supporting Datasets: Regional Connections](https://opendataphilly.org/datasets/bike-network-supporting-datasets/) on OpenDataPhilly. OpenDataPhilly lists it under: Parks / Recreation, Transportation.

## Versions

- `bike_regional_connections_2012.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PhiladelphiaBikeNetwork_SupportingDatasets ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Bike Network Supporting Datasets: Regional Connections (2012). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/bike-network-supporting-datasets/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
