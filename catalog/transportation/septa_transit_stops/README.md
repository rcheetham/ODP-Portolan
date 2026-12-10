# SEPTA Transit Stops

SEPTA bus, trolley and rail stops. SEPTA describes the layer as "Transit stops for Fall 2026 signup".

Source: [SEPTA Transit Stops](https://opendataphilly.org/datasets/septa-routes-stops-locations/) on OpenDataPhilly. OpenDataPhilly lists it under: Transportation.

## Versions

- `septa_transit_stops.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Transit_Stops_(Spring_2025) ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

SEPTA grants "a non-exclusive, non-assignable, non-transferable, limited and revocable right to use, reproduce and redistribute the datasets" under its [license agreement](https://wwww.septa.org/license-agreement/). SEPTA can revoke that right. The license asks for no attribution, and it forbids use of SEPTA trademarks and the SEPTA logo. The copyright notice on the same page limits website materials to non-commercial use. Read both before a commercial use.

## Citation

Copyright Southeastern Pennsylvania Transportation Authority. All Rights Reserved. SEPTA Transit Stops. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/septa-routes-stops-locations/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
