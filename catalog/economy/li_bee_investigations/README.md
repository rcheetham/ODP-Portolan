# Licenses and Inspections BEE Case Investigations

This dataset contains details and locations related to investigations conducted by the Business Education and Enforcement (BEE) Program, a program run by the Department of Licenses and Inspections Quality of Life and the Commerce Department. The program educates businesses on the law, ensures the businesses have the proper licenses and permits, and tells the businesses to fix any issues that are not meeting the standards required in Philadelphia.

Source: [Licenses and Inspections BEE Case Investigations](https://opendataphilly.org/datasets/licenses-and-inspections-bee-investigations/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `li_bee_investigations.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the bee_case_investigations ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Licenses and Inspections BEE Case Investigations. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-bee-investigations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
