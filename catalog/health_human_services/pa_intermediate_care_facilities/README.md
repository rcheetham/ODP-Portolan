# PA Intermediate Care Facilities

The PA Intermediate Care Facilities dataset includes facilities where care is provided to acute care patients who are medically stable but too unstable to be treated in alternative healthcare settings such as home, ambulatory, or traditional skilled long term care. When possible, efforts were made to confirm the rooftop location of each intermediate care facility.

Source: [PA Intermediate Care Facilities](https://opendataphilly.org/datasets/pa-doh-intermediate-care-facilities/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `pa_intermediate_care_facilities.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/DOH_IntermediateCareFacilities202609.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Health publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DOH_IntermediateCareFacilities202609.xml).

## Citation

Pennsylvania Department of Health. PA Intermediate Care Facilities. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-doh-intermediate-care-facilities/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
