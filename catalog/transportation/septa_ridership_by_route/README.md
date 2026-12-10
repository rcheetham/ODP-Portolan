# SEPTA Average Daily Ridership by Route

Average daily weekday unlinked passenger trips for each SEPTA route, by month. SEPTA states that it "does not include Regional Rail, Heavy Rail (BSL, MFL, NHSL), or CCT data".

Source: [SEPTA Average Daily Ridership by Route](https://opendataphilly.org/datasets/septa-ridership-statistics/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `septa_ridership_by_route.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Average_Daily_Ridership_By_Route ArcGIS table.

## License

SEPTA grants "a non-exclusive, non-assignable, non-transferable, limited and revocable right to use, reproduce and redistribute the datasets" under its [license agreement](https://wwww.septa.org/license-agreement/). SEPTA can revoke that right. The license asks for no attribution, and it forbids use of SEPTA trademarks and the SEPTA logo. The copyright notice on the same page limits website materials to non-commercial use. Read both before a commercial use.

## Citation

Copyright Southeastern Pennsylvania Transportation Authority. All Rights Reserved. SEPTA Average Daily Ridership by Route. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/septa-ridership-statistics/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
