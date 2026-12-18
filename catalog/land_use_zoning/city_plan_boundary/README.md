# City Plan Boundary

This layer was developed to aid the Surveys Division in planning, modifying and referencing the streets within a city plan of the City of Philadelphia. Examples include: building new streets, modifying existing streets, or observing current streets.

Source: [City Plan Boundary](https://opendataphilly.org/datasets/city-plan-boundary/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Planning / Zoning.

## Versions

- `city_plan_boundary.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the City_Plan_Boundary ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. City Plan Boundary. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/city-plan-boundary/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
