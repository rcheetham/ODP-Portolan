# NLCD Tree Canopy Cover in Pennsylvania

Percent tree canopy cover for Pennsylvania from the National Land Cover Database (NLCD), one raster per year from 2011 to 2021 (version v2021-4). Each pixel is 30 meters square and holds the percent of its area under tree canopy. The USDA Forest Service produced the data, and PASDA clipped it to a rectangle around the state, so it also covers parts of the neighboring states.

Source: [NLCD Tree Canopy Cover in Pennsylvania](https://opendataphilly.org/datasets/pa-usgs-nlcd-tree-canopy-cover/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment, Planning / Zoning.

## Versions

- `year=<YYYY>/nlcd_tree_canopy.tif` holds one year, as a Cloud Optimized GeoTIFF.
- The refresh reads a year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.tif` and never changes. The Item of the year lists every version with its dates and checksum.

`collection.json` links one STAC Item per year. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the zipped raster that the publisher posts for each year. The [source page](https://opendataphilly.org/datasets/pa-usgs-nlcd-tree-canopy-cover/) links them. It writes a Cloud Optimized GeoTIFF with 512-pixel tiles and embedded statistics, in the source's own projection. Each pixel keeps its value. An overview pixel is the average of the pixels below it. The value `254`, for an area that the producer did not process, stays at full resolution. No overview average includes it.

## License

The [source metadata](https://www.pasda.psu.edu/uci/FullMetadataDisplay.aspx?file=NLCD_2021_Tree_Canopy_Cover_PA_v2021-4.xml) says that the data "can be used without additional permissions or fees". It asks for the citation below.

## Citation

USDA Forest Service. 2023. USFS NLCD Percent Tree Canopy CONUS v2021-4. Sioux Falls, SD. Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
