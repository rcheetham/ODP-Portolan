# L&I Business Licenses

"Information regarding applications for licenses required by the City to conduct certain business activities." The data "includes license application type, applicant, property for which the license would be issued, application date, issue date, and expiration date."

Source: [L&I Business Licenses](https://opendataphilly.org/datasets/licenses-and-inspections-business-licenses/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Planning / Zoning, Real Estate / Land Records.

## Versions

- `li_business_licenses.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `business_licenses` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. L&I Business Licenses. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/licenses-and-inspections-business-licenses/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
