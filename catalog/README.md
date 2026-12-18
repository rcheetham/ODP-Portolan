# OpenDataPhilly in Portolan

Cloud-native copies of widely used datasets from
[OpenDataPhilly](https://opendataphilly.org/), the open data portal for the
Philadelphia region. Each collection is GeoParquet, with PMTiles for maps where
the data has geometry, and STAC metadata that describes the columns, the source,
and every version.

## What is here

The catalog groups its collections by the portal's own topics: property, land
use and zoning, licenses and inspections, public safety, 311 service requests,
boundaries, census geography, elections, transportation, and environment and
history. Collections are being added in stages. The list of children in
`catalog.json` is the current set.

## License

Most datasets are published by the City of Philadelphia under the City of
Philadelphia License, which reserves rights rather than granting them. The
terms state the city "reserves all rights in the database and any data
contained therein" and that data is offered "as is" and without warranty of
any kind. Read the [city's
terms](https://metadata.phila.gov/#help/help-faqs/what-are-the-terms-of-use/)
before you redistribute the data or use it commercially. A collection whose
source states a different license says so in its own README.

The SEPTA collections in `transportation` come from SEPTA under the [SEPTA
license agreement](https://wwww.septa.org/license-agreement/). It grants "a
non-exclusive, non-assignable, non-transferable, limited and revocable right
to use, reproduce and redistribute the datasets". SEPTA can revoke that right.
The copyright notice on the same page limits website materials to
non-commercial use.

## Provenance

This catalog is a mirror. The producer of each dataset, usually a City of
Philadelphia department, is listed in the `providers` of its collection, and
each collection links to its OpenDataPhilly page. A scheduled job checks every
source and publishes a new version when the data changes. Earlier versions stay
readable. The tooling is at
[rcheetham/ODP-Portolan](https://github.com/rcheetham/ODP-Portolan).

The collection thumbnails draw each default style over the
[Portolan Positron](https://tiles.portolan-sdi.org/basemaps/styles/portolan-positron.json)
basemap style, with tiles from the
[Protomaps OpenStreetMap PMTiles](https://source.coop/protomaps/openstreetmap).
Basemap: © OpenStreetMap contributors, Protomaps.

## Access

Each collection's README gives a query that reads its data over HTTP with
DuckDB, and its `AGENTS.md` gives join keys and worked queries.
