# Big Belly Waste Baskets (Trash Bins)

Big Belly brand waste baskets maintained/collected by the City of Philadelphia.

Source: [Big Belly Waste Baskets](https://opendataphilly.org/datasets/big-belly-waste-baskets-trash-bins/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `big_belly_baskets.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the WasteBaskets_Big_Belly ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Big Belly Waste Baskets (Trash Bins). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/big-belly-waste-baskets-trash-bins/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
