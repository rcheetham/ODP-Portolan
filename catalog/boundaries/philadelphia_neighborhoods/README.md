# Philadelphia Neighborhoods

This dataset includes neighborhood boundaries for 150+ neighborhoods in Philadelphia. The data was gathered from a mix of publicly available maps, including from the City of Philadelphia, the City Archives, the Philadelphia Inquirer, and user feedback.

Source: [Philadelphia Neighborhoods](https://opendataphilly.org/datasets/philadelphia-neighborhoods/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records.

## Versions

- `philadelphia_neighborhoods.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the GeoJSON file at https://raw.githubusercontent.com/opendataphilly/odp-data-storage/master/philadelphia-neighborhoods/philadelphia-neighborhoods.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

OpenDataPhilly publishes this data under its [terms](https://creativecommons.org/licenses/by/4.0/).

## Citation

OpenDataPhilly. Philadelphia Neighborhoods. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-neighborhoods/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
