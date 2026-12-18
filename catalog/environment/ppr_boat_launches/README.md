# PPR Boat Launches

Boat launches across the city are places where boats (kayaks, canoes, and or motorboats) can be launched onto the Schuylkill River or Delaware River. This dataset identifies the boat launches/ramps located on PPR property or boat launches PPR administers directly.

Source: [PPR Boat Launches](https://opendataphilly.org/datasets/ppr-boat-launches/) on OpenDataPhilly. OpenDataPhilly lists it under: Parks / Recreation, Transportation.

## Versions

- `ppr_boat_launches.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PPR_Boat_Launches ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PPR Boat Launches. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ppr-boat-launches/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
