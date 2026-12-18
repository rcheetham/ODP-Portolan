# Boost Your Business Program

The City of Philadelphia is launching Boost Your Business, a fund for equitable business growth. Businesses owned by people of color face unique barriers in accessing resources and opportunities, which was only worsened by the COVID-19 pandemic.

Source: [Boost Your Business Program](https://opendataphilly.org/datasets/boost-business/) on OpenDataPhilly. OpenDataPhilly lists it under: Economy, Real Estate / Land Records.

## Versions

- `boost_your_business.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the boost_your_business ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Boost Your Business Program. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/boost-business/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
