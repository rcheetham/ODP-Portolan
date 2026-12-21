# COVID-19 Vaccinations (by Census Tract)

COVID datasets are now a snapshot in time from 2020 - December 2024. Shows distribution counts of first and second dose, as well as total dose information for all vaccinations performed by the health department. This collection mirrors the `covid_vaccines_by_census_tract` table of the dataset.

Source: [COVID-19 Vaccinations](https://opendataphilly.org/datasets/covid-19-vaccinations/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Health / Human Services.

## Versions

- `covid_vaccines_by_census_tract.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the `covid_vaccines_by_census_tract` table on the City's Carto SQL API. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. COVID-19 Vaccinations (by Census Tract). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/covid-19-vaccinations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
