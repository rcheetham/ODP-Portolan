# Public School Catchment Areas, Elementary School

Catchment areas of the School District of Philadelphia's elementary schools for the current school year. A catchment is the area whose students the school serves by address.

Source: [Public School Catchment Areas, Elementary School](https://opendataphilly.org/datasets/sdp-school-catchment-areas/) on OpenDataPhilly. OpenDataPhilly lists it under: Education.

## Versions

- `sdp_catchments_es.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped shapefile at https://cdn.philasd.org/offices/performance/Open_Data/School_Information/School_Catchment/SDP_Catchment_2627.zip. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

School District of Philadelphia publishes this data under its [terms](https://cdn.philasd.org/offices/performance/Open_Data/School-District-Data-Sets-Terms-of-Use.pdf).

## Citation

School District of Philadelphia. Public School Catchment Areas, Elementary School. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/sdp-school-catchment-areas/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
