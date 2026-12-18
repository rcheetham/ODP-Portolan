# Sanitation Collection Day Boundary (boundary lines)

The data is used to determine the day of sanitation collection (rubbish and recycling) for a given location and set of households in the City of Philadelphia. The file is also used to aggregate data such as households, tonnage, and mileage. This collection mirrors the `Rubbish_Recyc_Coll_Bnd_Arcs` service of the dataset.

Source: [Sanitation Collection Day Boundary](https://opendataphilly.org/datasets/sanitation-collection-day-boundary/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Health / Human Services.

## Versions

- `collection_day_boundaries_arc.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Rubbish_Recyc_Coll_Bnd_Arcs ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Sanitation Collection Day Boundary (boundary lines). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/sanitation-collection-day-boundary/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
