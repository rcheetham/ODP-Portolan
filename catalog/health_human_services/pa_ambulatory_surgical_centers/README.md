# PA Ambulatory Surgical Centers

Data includes location points of Pennsylvania ambulatory surgical centers, facilities for surgeries to be performed on a person who is admitted to and discharged from the location on the same day.

Source: [PA Ambulatory Surgical Centers](https://opendataphilly.org/datasets/pa-doh-ambulatory-surgical-centers/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `pa_ambulatory_surgical_centers.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/DOH_Ambulatory_Surgery_Centers202509.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Health publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DOH_Ambulatory_Surgery_Centers202509.xml).

## Citation

Pennsylvania Department of Health. PA Ambulatory Surgical Centers. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-doh-ambulatory-surgical-centers/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
