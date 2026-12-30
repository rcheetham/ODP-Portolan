# Digital Elevation Model (DEM)

The elevation of the ground in Philadelphia, in feet, from LiDAR. There is one raster for each survey year: 2008, 2010, 2015, 2018, 2022 and 2025. The pixels are 3 to 5 feet square.

Source: [Digital Elevation Model](https://opendataphilly.org/datasets/digital-elevation-model-dem/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Versions

- `year=<YYYY>/digital_elevation_model.tif` holds one year, as a Cloud Optimized GeoTIFF.
- The refresh reads a year again only when its source file changed. The outgoing file of that year stays at `versions/<YYYY>/<version>.tif` and never changes. The Item of the year lists every version with its dates and checksum.

`collection.json` links one STAC Item per year. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the raster file that the publisher posts for each year. The [source page](https://opendataphilly.org/datasets/digital-elevation-model-dem/) links them. It writes a Cloud Optimized GeoTIFF with 512-pixel tiles and embedded statistics, in the source's own projection. Each pixel keeps its value. An overview pixel is the average of the pixels below it. Empty pixels get the value -32767 in every year. The refresh joins the map tiles of 2025 into one raster. The 2018 raster comes from the file geodatabase of the 2018 LiDAR products.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Digital Elevation Model (DEM). Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/digital-elevation-model-dem/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
