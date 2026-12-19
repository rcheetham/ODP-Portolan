# PA Municipality Boundaries

Boundaries of municipalities within Pennsylvania as delineated for the PennDOT Type 10 general highway maps. Additional information comes from the Pennsylvania Bureau of Municipal Services.

Source: [PA Municipality Boundaries](https://opendataphilly.org/datasets/pa-dot-municipality-boundaries/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation, Planning / Zoning.

## Versions

- `pa_municipalities.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/PaMunicipalities2026_10.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Transportation publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PaMunicipalities2026_10.xml).

## Citation

Pennsylvania Department of Transportation. PA Municipality Boundaries. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dot-municipality-boundaries/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
