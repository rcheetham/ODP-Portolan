# Zoning Steep Slope Protected Area

Boundaries of the City's Steep Slope Overlay district enacted under Section 14-704(2) of the Zoning Code of December 2011 and made effective August 22, 2012. See code for further details.

Source: [Zoning Steep Slope Protected Area](https://opendataphilly.org/datasets/zoning-steep-slope-protected-area/) on OpenDataPhilly. OpenDataPhilly lists it under: Planning / Zoning.

## Versions

- `zoning_steep_slope.parquet` is the current extract. `collection.json` names its version in `version`.
- Each earlier version stays at `versions/<version>.parquet` and never changes. `collection.json` lists every version with its dates and checksum.

`collection.json` lists the columns in `table:columns`. [AGENTS.md](AGENTS.md) describes them and gives queries.

## Processing Notes

The scheduled refresh extracts each version from the Zoning_SteepSlopeProtectArea_r ArcGIS FeatureServer. It reprojects the geometry to longitude and latitude (CRS84), repairs invalid geometries, sorts the rows along a Hilbert curve, and builds vector tiles.

## License

City of Philadelphia publishes this data under its [terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/).

## Citation

City of Philadelphia. Zoning Steep Slope Protected Area. Retrieved from [OpenDataPhilly](https://opendataphilly.org/datasets/zoning-steep-slope-protected-area/). Mirrored on Source Cooperative at [opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).
