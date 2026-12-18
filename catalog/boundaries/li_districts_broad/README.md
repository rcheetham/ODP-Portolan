# Licenses and Inspections Districts (broad)

District Boundaries for the Department of Licenses & Inspections are pre 2014. Districts Broad refers to the five districts which contain their own district offices and are a method the department uses to assign and analyze work. This collection mirrors the `DISTRICTS_BROAD` service of the dataset.

Source: [Licenses and Inspections Districts](https://opendataphilly.org/datasets/licenses-and-inspections-districts/) on OpenDataPhilly. OpenDataPhilly lists it under: Boundaries, Economy, Real Estate / Land Records.

## Versions

- `li_districts_broad.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the DISTRICTS_BROAD ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections Districts (broad). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-districts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
