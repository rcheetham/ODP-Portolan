# Taking Care of Business Trees Planted

Trees planted by the Department of Commerce's Taking Care of Business (TCB) program. Trees are planted in partnership with Philadelphia Parks and Recreation and are maintained by TCB partner organizations.

Source: [Taking Care of Business Trees Planted](https://opendataphilly.org/datasets/tcb-trees-planted/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Environment.

## Versions

- `tcb_trees.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the tcb_trees ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Taking Care of Business Trees Planted. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/tcb-trees-planted/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
