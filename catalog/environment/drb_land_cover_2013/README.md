# Delaware River Basin High-Resolution Land Cover (2013)

Land cover in the Delaware River Basin and the counties around it, in twelve classes at a resolution of 1 meter. It covers Delaware, Maryland and the District of Columbia, and parts of New Jersey, New York and Pennsylvania. The University of Vermont Spatial Analysis Laboratory mapped it from LiDAR and aerial imagery.

Source: [Delaware River Basin High-Resolution Land Cover](https://opendataphilly.org/datasets/delaware-river-basin-high-resolution-land-cover/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning.

## Versions

- `drb_land_cover_2013.tif` is the current Cloud Optimized GeoTIFF. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.tif` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the classes in `classification:classes`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped raster at https://www.pasda.psu.edu/download/uvm_spatialanalysislab/Revision2/landcover_2013_delawareriverbasin.zip. It writes a Cloud Optimized GeoTIFF with 512-pixel tiles, nearest-neighbour overviews, embedded statistics and a color table, in the source's own projection. The source stores 4-bit pixels. The COG stores the same values as 8-bit pixels, and marks the background value `0` as nodata. The source gives its projection without a code, and the COG names it as EPSG:5070.

## License

OpenDataPhilly states no license. It says that the laboratory requests attribution "in any publications, reports, derivative datasets, etc." The [source metadata](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=landcover_2013_delawareriverbasin.xml) disclaims all warranties.

## Citation

University of Vermont Spatial Analysis Laboratory. High-Resolution Land Cover, Delaware River Basin, 2013. Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
