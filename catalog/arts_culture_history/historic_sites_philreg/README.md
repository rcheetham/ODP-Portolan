# Philadelphia Registered Historic Properties

Historic sites listed on the Philadelphia Register of Historic Places. Data was updated by the Philadelphia City Planning Commission in July 2017.

Source: [Philadelphia Registered Historic Properties](https://opendataphilly.org/datasets/philadelphia-registered-historic-properties/) on OpenDataPhilly. OpenDataPhilly lists it under: Arts / Culture / History, Parks / Recreation, Planning / Zoning, Real Estate / Land Records.

## Versions

- `historic_sites_philreg.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `historic_sites_philreg` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Registered Historic Properties. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-registered-historic-properties/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
