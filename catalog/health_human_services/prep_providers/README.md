# PrEP Providers

This point layer contains the locations of PrEP providers in the City of Philadelphia.

Source: [PrEP Providers](https://opendataphilly.org/datasets/prep-providers/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `prep_providers.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PrEP_PROVIDERS ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. PrEP Providers. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/prep-providers/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
