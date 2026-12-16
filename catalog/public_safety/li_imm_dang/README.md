# L&I Imminently Dangerous Buildings

Buildings that the Department of Licenses and Inspections cited as imminently dangerous. The City publishes them with the code violations dataset.

Source: [L&I Imminently Dangerous Buildings](https://opendataphilly.org/datasets/licenses-and-inspections-code-violations/) on OpenDataPhilly. OpenDataPhilly lists it under: Public Safety, Real Estate / Land Records.

## Versions

- `li_imm_dang.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `imm_dang` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. L&I Imminently Dangerous Buildings. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-code-violations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
