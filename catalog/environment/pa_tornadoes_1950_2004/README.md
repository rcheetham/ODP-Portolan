# PA Tornadoes, 1950-2004

Data includes location touchdown points and corresponding dates of Tornadoes in Pennsylvania from 1950 to 2004, according to the National Weather Service's Storm Prediction Center (SPC). Data originates from the Severe Thunderstorm Database and the National Oceanic and Atmosphere Administration Storm Data publication.

Source: [PA Tornadoes, 1950-2004](https://opendataphilly.org/datasets/pa-noaa-tornadoes-1950-2004/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Public Safety.

## Versions

- `pa_tornadoes_1950_2004.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the NationalWeatherService ArcGIS MapServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

NOAA Storm Prediction Center publishes this data under its [terms](https://opendataphilly.org/datasets/pa-noaa-tornadoes-1950-2004/).

## Citation

NOAA Storm Prediction Center. PA Tornadoes, 1950-2004. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/pa-noaa-tornadoes-1950-2004/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
