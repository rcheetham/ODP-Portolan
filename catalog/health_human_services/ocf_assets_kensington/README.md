# OCF Assets Kensington

Office of Children and Families (OCF) assets are “brick-and-mortar” locations that offer OCF-funded services and resources. This includes Out-of-School Time, Truancy Intervention and Prevention Services, PHLpreK, and free meal sites as well as Juvenile Justice programs and Child Welfare Diversion services.

Source: [OCF Assets Kensington](https://opendataphilly.org/datasets/ocf-assets-kensington/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `ocf_assets_kensington.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the ocf_assets_kensington ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. OCF Assets Kensington. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/ocf-assets-kensington/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
