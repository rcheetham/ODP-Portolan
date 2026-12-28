# Pennsylvania High-Resolution Tree Canopy (2006-2008)

Tree canopy in Pennsylvania at a resolution of 1 meter, mapped to the scale of individual trees. The University of Vermont Spatial Analysis Laboratory mapped it from LiDAR of 2006 to 2008, together with later aerial imagery.

Source: [Pennsylvania High-Resolution Tree Canopy](https://opendataphilly.org/datasets/pa-high-resolution-tree-canopy/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Parks / Recreation.

## Versions

- `pa_tree_canopy_2006_2008.tif` is the current Cloud Optimized GeoTIFF. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.tif` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the classes in `classification:classes`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped raster at https://www.pasda.psu.edu/download/uvm_spatialanalysislab/PA_TreeCanopy_HiRes_2006_2008.zip. It writes a Cloud Optimized GeoTIFF with 512-pixel tiles, nearest-neighbour overviews, embedded statistics and a color table, in the source's own projection. The source stores 1-bit pixels. The COG stores the same values as 8-bit pixels.

## License

OpenDataPhilly states no license. It says that the laboratory requests attribution "in any publications, reports, derivative datasets, etc." The [source metadata](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=treecanopy_2006_2008_pennsylvania_albers.xml) disclaims all warranties.

## Citation

University of Vermont Spatial Analysis Laboratory. High-Resolution Tree Canopy Map for Pennsylvania, 2006-2008. Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
