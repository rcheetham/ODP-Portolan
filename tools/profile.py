#!/usr/bin/env python3
"""Profile published collections, as evidence for the field notes in AGENTS.md.

For each column: the type, the null count, the distinct count, the minimum
and maximum, and the most common values. For geometry: the count per
geometry type. Every fact in a collection's AGENTS.md is quoted from a
source or measured, and this is the measurement.

    python3 tools/profile.py bike_network street_centerline
    python3 tools/profile.py --top 10 ppr_tree_inventory
    python3 tools/profile.py --year 2025 crime_incidents

Reads the published files over HTTP with DuckDB.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from stac_versions import rel  # noqa: E402

CATALOG = Path(__file__).resolve().parent.parent / "catalog"
BASE = "https://data.source.coop/opendataphilly/odp-portolan"


def profile(con, collection: str, top: int, year: str | None = None) -> None:
    folder = rel(CATALOG, collection)
    part = f"year={year}/" if year else ""
    url = f"{BASE}/{folder}/{part}{collection}.parquet"
    con.execute(f"CREATE OR REPLACE TEMP TABLE t AS SELECT * FROM read_parquet('{url}')")
    print(f"\n## {collection}  rows={con.execute('SELECT count(*) FROM t').fetchone()[0]}")
    for name, kind in con.execute("SELECT column_name, column_type FROM (DESCRIBE t)").fetchall():
        if name == "bbox":
            continue
        if name == "geometry":
            types = con.execute("SELECT ST_GeometryType(geometry)::VARCHAR, count(*) FROM t "
                                "GROUP BY 1 ORDER BY 2 DESC").fetchall()
            print(f"  geometry: {types}")
            continue
        q = f'"{name}"'
        nulls, distinct = con.execute(
            f"SELECT count(*) FILTER (WHERE {q} IS NULL), count(DISTINCT {q}) FROM t").fetchone()
        low, high = con.execute(f"SELECT min({q})::VARCHAR, max({q})::VARCHAR FROM t").fetchone()
        common = con.execute(f"SELECT {q}::VARCHAR, count(*) FROM t GROUP BY 1 "
                             f"ORDER BY 2 DESC LIMIT {top}").fetchall()
        common = [(str(v)[:40], n) for v, n in common]
        print(f"  {name} [{kind}] nulls={nulls} distinct={distinct} "
              f"min={str(low)[:30]} max={str(high)[:30]} top={common}")


def main() -> int:
    import duckdb

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("collections", nargs="+")
    parser.add_argument("--top", type=int, default=6, help="most common values to show")
    parser.add_argument("--year", help="profile one year file of a yearly collection")
    args = parser.parse_args()
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs; INSTALL spatial; LOAD spatial;")
    for collection in args.collections:
        profile(con, collection, args.top, args.year)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
