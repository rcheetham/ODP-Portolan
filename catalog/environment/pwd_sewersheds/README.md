# PWD Sewersheds

A sewershed is the area of land where all the sewers flow to a single end point, in most cases it is a regulator/permitted outfall, but in cases when the flow can be split between multiple regulators/permitted outfalls, the area above the point of split is treated as a separate sewershed.

Source: [PWD Sewersheds](https://opendataphilly.org/datasets/pwd-sewersheds/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning.

## Versions

- `pwd_sewersheds.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Sewersheds ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PWD Sewersheds. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pwd-sewersheds/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
