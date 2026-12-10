# SEPTA Regional Rail Station Summary

SEPTA describes this file as "a snapshot of Regional Rail ridership across various stations from 2017 to 2024". SEPTA's Traffic Department counts riders by hand every other year, on one representative weekday, Saturday and Sunday. SEPTA collected no data in 2020 or 2021. The 2024 figures are estimates from the 2023 census, adjusted with 2024 revenue trends.

Source: [SEPTA Regional Rail Station Summary](https://opendataphilly.org/datasets/septa-ridership-statistics/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `septa_regional_rail_station_summary.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Regional_Rail_Station_Summary ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

SEPTA grants "a non-exclusive, non-assignable, non-transferable, limited and revocable right to use, reproduce and redistribute the datasets" under its [license agreement](https://wwww.septa.org/license-agreement/). SEPTA can revoke that right. The license asks for no attribution, and it forbids use of SEPTA trademarks and the SEPTA logo. The copyright notice on the same page limits website materials to non-commercial use. Read both before a commercial use.

## Citation

Copyright Southeastern Pennsylvania Transportation Authority. All Rights Reserved. SEPTA Regional Rail Station Summary. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/septa-ridership-statistics/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
