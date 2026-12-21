# PA School Districts

School districts as defined by Pennsylvania Department of Transportation, Bureau of Planning and Research, Cartographic Information Division.

Source: [PA School Districts](https://opendataphilly.org/datasets/pa-dot-school-districts/) on OpenDataPhilly. OpenDataPhilly lists it under: Education, Transportation.

## Versions

- `pa_school_districts.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the PennDOT ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Transportation publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=PaSchoolDistricts2026_10.xml).

## Citation

Pennsylvania Department of Transportation. PA School Districts. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-dot-school-districts/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
