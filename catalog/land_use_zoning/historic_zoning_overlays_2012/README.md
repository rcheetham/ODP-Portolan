# Historic Zoning Overlay Districts (2012)

The City of Philadelphia made a major revision of the zoning code and base maps in 2012. These shapefiles provide a few historic versions of zoning data up to the time of the zoning code change.

Source: [Historic Zoning Overlay Districts](https://opendataphilly.org/datasets/historic-philadelphia-zoning/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning, Real Estate / Land Records.

## Versions

- `historic_zoning_overlays_2012.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped shapefile at https://raw.githubusercontent.com/opendataphilly/odp-data-storage/master/philadelphia-zoning/zoning-overlay-philadelphia-2012-08.zip. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Historic Zoning Overlay Districts (2012). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/historic-philadelphia-zoning/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
