# Center City District Police Boundary

The Center City District (CCD) is a business improvement district. The mission is to keep Center City clean, safe, and fun. This collection mirrors the `CCD_POLICE` service of the dataset.

Source: [Center City District Police Boundary](https://opendataphilly.org/datasets/center-city-district-police-boundary/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Public Safety.

## Versions

- `ccd_police.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the CCD_POLICE ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Center City District Police Boundary. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/center-city-district-police-boundary/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
