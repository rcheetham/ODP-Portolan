# PA Community Mental Health Centers

The PA Community Mental Health Centers a database of facilities that provide prevention, treatment, and rehabilitation mental health service, sometimes organized as a practical alternative to the largely custodial care given in mental hospitals. When possible, efforts were made to confirm the rooftop location of each community mental health center.

Source: [PA Community Mental Health Centers](https://opendataphilly.org/datasets/pa-doh-community-mental-health-facilities/) on OpenDataPhilly. OpenDataPhilly lists it under: Health / Human Services.

## Versions

- `pa_community_mental_health_centers.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the newest GeoJSON release that the OpenDataPhilly record links. The first was https://www.pasda.psu.edu/json/DOH_CommunityMentalHealthCenters202509.geojson. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

Pennsylvania Department of Health publishes this data under its [terms](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=DOH_CommunityMentalHealthCenters202509.xml).

## Citation

Pennsylvania Department of Health. PA Community Mental Health Centers. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-doh-community-mental-health-facilities/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
