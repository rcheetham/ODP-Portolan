# Sharps Drop Boxes

This point layer contains the locations of sharps (needle) drop boxes in the City of Philadelphia.

Source: [Sharps Drop Boxes](https://opendataphilly.org/datasets/sharps-drop-boxes/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `sharps_drop_boxes.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Sharps_Drop_Boxes ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Sharps Drop Boxes. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/sharps-drop-boxes/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
