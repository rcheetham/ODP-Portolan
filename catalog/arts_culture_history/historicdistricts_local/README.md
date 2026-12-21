# Philadelphia Registered Historic Districts

Historic districts listed on the Philadelphia Register. Data was updated by the Philadelphia City Planning Commission in August 2017.

Source: [Philadelphia Registered Historic Districts](https://opendataphilly.org/datasets/philadelphia-registered-historic-districts/) on OpenDataPhilly. OpenDataPhilly lists it under: Arts / Culture / History, Parks / Recreation, Planning / Zoning, Real Estate / Land Records.

## Versions

- `historicdistricts_local.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `historicdistricts_local` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Philadelphia Registered Historic Districts. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/philadelphia-registered-historic-districts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
