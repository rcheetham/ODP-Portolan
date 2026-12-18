# Licenses and Inspections Permit Documents

This dataset contains information about eCLIPSE permit documents of the three following types: certificates of occupancy, variances, and denials. The document link field takes users to the documents themselves.

Source: [Licenses and Inspections Permit Documents](https://opendataphilly.org/datasets/licenses-and-inspections-permit-documents/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Real Estate / Land Records.

## Versions

- `li_permit_documents.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the permit_documents ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections Permit Documents. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-permit-documents/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
