# PA Nursing Homes

The PA Nursing Homes dataset includes facilities for people who don't need to be in a hospital but can't be cared for at home. When possible, efforts were made to confirm the rooftop location of each nursing home.

Source: [PA Nursing Homes](https://opendataphilly.org/datasets/pa-doh-nursing-homes/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `pa_nursing_homes.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/DOH_NursingHome202609.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Health publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DOH_NursingHome202609.xml).

## Citation

Pennsylvania Department of Health. PA Nursing Homes. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-doh-nursing-homes/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
