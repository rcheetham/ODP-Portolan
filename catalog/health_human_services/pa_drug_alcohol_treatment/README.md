# PA Drug Alcohol Treatment Facilities

The PA Drug Alcohol Treatment Facilities dataset includes facilities that specialize in the evaluation and treatment of drug addiction, alcoholism and associated disorders. When possible, efforts were made to confirm the rooftop location of each drug and alcohol treatment facility.

Source: [PA Drug Alcohol Treatment Facilities](https://opendataphilly.org/datasets/pa-doh-drug-alcohol-treatment-facilities/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `pa_drug_alcohol_treatment.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/DOH_DrugAlcoholTreatmentFacilities202512.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Health publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DOH_DrugAlcoholTreatmentFacilities202512.xml).

## Citation

Pennsylvania Department of Health. PA Drug Alcohol Treatment Facilities. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-doh-drug-alcohol-treatment-facilities/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
