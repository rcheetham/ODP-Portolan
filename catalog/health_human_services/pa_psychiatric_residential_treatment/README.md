# PA Psychiatric Residential Treatment Facilities

The PA Psychiatric Residential Treatment Facilities dataset includes facilities that provide out-of-home psychiatric care to children, adolescents, and young adults in a non-hospital, highly structured setting. When possible, efforts were made to confirm the rooftop location of each psychiatric residential treatment facility.

Source: [PA Psychiatric Residential Treatment Facilities](https://opendataphilly.org/datasets/pa-doh-psychiatric-residential-treatment-facilities/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `pa_psychiatric_residential_treatment.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/DOH_PsychiatricResidentialTreatFacilities202512.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Health publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DOH_PsychiatricResidentialTreatFacilities202512.xml).

## Citation

Pennsylvania Department of Health. PA Psychiatric Residential Treatment Facilities. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-doh-psychiatric-residential-treatment-facilities/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
