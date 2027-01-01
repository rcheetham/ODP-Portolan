# LiDAR Point Cloud

LiDAR points of Philadelphia, as one Cloud Optimized Point Cloud (COPC) file per survey year. Each point has a position, a height in feet, and a class such as ground. The survey years are 2008, 2010, 2015, 2018, 2022 and 2025. They are added one at a time.

Source: [LiDAR Point Cloud](https://opendataphilly.org/datasets/lidar-las-data/) on OpenDataPhilly. OpenDataPhilly lists it under: Environment.

## Files

`year=<YYYY>/lidar_point_cloud.copc.laz` holds one survey year. The files are large, but a COPC reader fetches only the points it needs. PDAL, QGIS and web viewers for COPC open the address of a file as one point cloud.

`collection.json` links one STAC Item per year. [AGENTS.md](AGENTS.md) describes the points and shows how to read them.

## Versions

The scheduled refresh does not touch this collection. The surveys are finished, and each file was made once.

## Processing Notes

The points come from the LAS files at https://www.pasda.psu.edu/download/phillyLiDAR/. PDAL converted each map tile to COPC, and a check compared every point with its source file. Then the tiles of a year were joined into one COPC file, and a second check compared every point again. The points keep their coordinates in state plane feet. Points far outside the city or its heights were left out, and the Item of the year lists them.

Two years have gaps, because of faults in the source files. In 2008 one map tile is missing. In 2025 eight map tiles are not complete. [AGENTS.md](AGENTS.md) gives their places.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. LiDAR Point Cloud. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/lidar-las-data/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
