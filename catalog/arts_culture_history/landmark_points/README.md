# City Landmarks (points)

An inventory of cultural landmarks within Philadelphia, used to populate the City's basemap. This collection holds the landmark points.

Source: [City Landmarks](https://opendataphilly.org/datasets/city-landmarks/) on OpenDataPhilly. OpenDataPhilly lists it under: Arts / Culture / History, Parks / Recreation.

## Versions

- `landmark_points.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Landmark_Points ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

The City of Philadelphia publishes this data under its [terms of use](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. City Landmarks (points). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/city-landmarks/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
