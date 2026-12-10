# SEPTA Average Daily Ridership by Mode

Average daily weekday unlinked passenger trips for each SEPTA mode, by month. SEPTA counts a passenger "every time they board a bus, trolley, or train". SEPTA states that the data "supplement – but do not replace – data provided for official financial or legal reporting requirements".

Source: [SEPTA Average Daily Ridership by Mode](https://opendataphilly.org/datasets/septa-ridership-statistics/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `septa_ridership_by_mode.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Average_Daily_Ridership_By_Mode ArcGIS table.

## License

SEPTA grants "a non-exclusive, non-assignable, non-transferable, limited and revocable right to use, reproduce and redistribute the datasets" under its [license agreement](https://wwww.septa.org/license-agreement/). SEPTA can revoke that right. The license asks for no attribution, and it forbids use of SEPTA trademarks and the SEPTA logo. The copyright notice on the same page limits website materials to non-commercial use. Read both before a commercial use.

## Citation

Copyright Southeastern Pennsylvania Transportation Authority. All Rights Reserved. SEPTA Average Daily Ridership by Mode. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/septa-ridership-statistics/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
