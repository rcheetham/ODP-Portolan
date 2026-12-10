# ODP-Portolan

Metadata and refresh pipeline for a [Portolan](https://www.portolan-sdi.org/)
catalog of widely used [OpenDataPhilly](https://opendataphilly.org/) datasets,
published to Source Cooperative at
[opendataphilly/odp-portolan](https://source.coop/opendataphilly/odp-portolan).

Each dataset becomes a collection: GeoParquet for analysis, PMTiles for maps,
and STAC metadata with column descriptions, provenance, and a version history.
A scheduled GitHub Actions job checks each source and publishes a new version
only when the data changed. Earlier versions stay readable.

The design follows
[nlebovits/phl-housing-demo](https://github.com/nlebovits/phl-housing-demo).

**`catalog/` is the published catalog.** Everything in it is published.
Everything outside it never is. The data itself never enters git.

| Kind | Where | Example |
|---|---|---|
| Tracked and published | inside `catalog/` | STAC JSON, `README.md`, `AGENTS.md`, thumbnails |
| Tracked, never published | outside `catalog/` | `tools/`, `tests/`, `docs/`, this README, `catalog.publish.yaml` |
| Neither | gitignored | GeoParquet, PMTiles, credentials |

## Status

The catalog holds the City's ArcGIS layers and tables in topic subcatalogs
named after OpenDataPhilly categories. Each collection lists all of its
OpenDataPhilly categories in `keywords`. The scheduled refresh in
[docs/refresh.md](docs/refresh.md) extracts and versions them. Later phases add
SEPTA, the Carto tables, the large tables (311, crime, transfers, violations,
permits, election results) partitioned by year, and then static files.

## Running the gates

```bash
python3 -m venv .venv
.venv/bin/pip install 'rashid>=0.5.2,<0.6.0' stac-check
.venv/bin/python3 tests/run_all.py
```

CI runs the same gates on every pull request.

## License

The data is published by the City of Philadelphia and other agencies under
their own terms; see [catalog/README.md](catalog/README.md). The tooling in
this repository is licensed under Apache-2.0. See [LICENSE](LICENSE).
