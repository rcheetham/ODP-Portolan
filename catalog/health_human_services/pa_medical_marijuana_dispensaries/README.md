# PA Medical Marijuana Dispensaries

The PA Medical Marijuana Dispensaries dataset includes facilities where medical marijuana is dispensed. When possible, efforts were made to confirm the rooftop location of each medical marijuana dispensary.

Source: [PA Medical Marijuana Dispensaries](https://opendataphilly.org/datasets/pa-doh-medical-marijuana-dispensaries/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `pa_medical_marijuana_dispensaries.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/DOH_MedicalMarijuanaDispensaries202501.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Health publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DOH_MedicalMarijuanaDispensaries202501.xml).

## Citation

Pennsylvania Department of Health. PA Medical Marijuana Dispensaries. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-doh-medical-marijuana-dispensaries/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
