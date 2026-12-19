# PA Home Health Agencies

Locations of home health care agencies in Pennsylvania, according to the PA Department of Health's Quality Assurance Database. Home Health care agencies specialize in providing skilled nursing services, home health aides, and other therapeutic services, such as physical therapy, in patients' homes.

Source: [PA Home Health Agencies](https://opendataphilly.org/datasets/pa-doh-home-health-agencies/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `pa_home_health_agencies.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/DOH_HomeHealthAgencies202512.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Health publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DOH_HomeHealthAgencies202512.xml).

## Citation

Pennsylvania Department of Health. PA Home Health Agencies. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-doh-home-health-agencies/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
