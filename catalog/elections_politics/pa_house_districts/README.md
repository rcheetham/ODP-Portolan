# PA State House of Representatives Districts

Data includes boundaries of Pennsylvania House of Representatives Legislative Districts, along with name and party affiliation of each district's legislator.

Source: [PA State House of Representatives Districts](https://opendataphilly.org/datasets/pa-dot-state-house-of-representatives-districts/) on OpenDataPhilly. OpenDataPhilly lists it under: Elections / Politics.

## Versions

- `pa_house_districts.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/PaHouse2026_10.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Transportation publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PaHouse2026_10.xml).

## Citation

Pennsylvania Department of Transportation. PA State House of Representatives Districts. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dot-state-house-of-representatives-districts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
