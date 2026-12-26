#!/usr/bin/env python3
"""Load the earlier editions of a collection as archived versions.

``tools/history/<coll>.json`` lists the editions, oldest first:

    {"editions": [{"version": "2012-07", "label": "school year 2012-13",
                   "url": "...", "member": "Catchment_ES_2012.shp",
                   "rename": {"ES_Gr": "ES_Grade"}}, ...]}

``compute`` gives a SQL expression over the edition's columns for a template
column, such as ``lpad(CAST(DIVSN AS VARCHAR), 2, '0')``. Every key except
``version``, ``label``, ``rename`` and ``compute`` replaces that key of
the collection's ``sources.json`` entry for the extract, so an edition can
come from another file, service or route. ``refresh.py --backfill`` extracts
each edition the archive does not hold yet, gives it the columns of the
current file, and records it as ``version-<version>`` at
``versions/<version>.parquet``. The current version does not change.

The current file is the template. A template column that an edition lacks
is null. An edition column that the template lacks is dropped. Names match
without regard to case, after ``rename``.
"""
from __future__ import annotations

import json
from pathlib import Path

import duckdb

import extract as extractor

HISTORY = Path(__file__).resolve().parent / "history"


def editions(collection: str) -> list[dict] | None:
    path = HISTORY / f"{collection}.json"
    return json.loads(path.read_text(encoding="utf-8"))["editions"] if path.exists() else None


def conform(src: Path, template: Path, out: Path, rename: dict[str, str],
            compute: dict[str, str] | None = None) -> dict[str, list[str]]:
    """Write ``src`` with the columns and types of ``template`` to ``out``."""
    con = duckdb.connect()
    con.execute("INSTALL spatial; LOAD spatial;")
    want = con.execute(f"DESCRIBE SELECT * FROM '{template.as_posix()}'").fetchall()
    have = [r[0] for r in con.execute(f"DESCRIBE SELECT * FROM '{src.as_posix()}'").fetchall()]
    by_name = {rename.get(h, h).lower(): h for h in have}
    select, blank, compute = [], [], compute or {}
    for name, kind, *_ in want:
        source = by_name.get(name.lower())
        if name in compute:
            select.append(f'CAST({compute[name]} AS {kind}) AS "{name}"')
        elif source is None:
            select.append(f'NULL::{kind} AS "{name}"')
            blank.append(name)
        elif kind.startswith("GEOMETRY"):
            select.append(f'"{source}" AS "{name}"')
        else:
            # CAST, not TRY_CAST: a value that does not fit stops the edition.
            select.append(f'CAST("{source}" AS {kind}) AS "{name}"')
    used = {by_name[n.lower()] for n, *_ in want if n.lower() in by_name and n not in compute}
    used |= {h for h in have if any(h in e for e in compute.values())}
    staged = out.with_suffix(".unsorted.parquet")
    out.parent.mkdir(parents=True, exist_ok=True)
    con.execute(f"COPY (SELECT {', '.join(select)} FROM '{src.as_posix()}') "
                f"TO '{staged.as_posix()}' (FORMAT parquet)")
    if any(k.startswith("GEOMETRY") for _, k, *_ in want):
        extractor.hilbert_sort(staged, out)
        staged.unlink()
    else:
        staged.replace(out)
    return {"blank": blank, "dropped": sorted(set(have) - used)}


if __name__ == "__main__":  # a self-check of the column mapping
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        con = duckdb.connect()
        con.execute(f"COPY (SELECT 1::BIGINT AS id, 'a' AS ES_Grade, 'x' AS new_only) TO '{tmp}/t.parquet'")
        con.execute(f"COPY (SELECT '7' AS ID, 'b' AS ES_Gr, 'z' AS ES_Short) TO '{tmp}/s.parquet'")
        report = conform(tmp / "s.parquet", tmp / "t.parquet", tmp / "o.parquet", {"ES_Gr": "ES_Grade"})
        got = con.execute(f"SELECT * FROM '{tmp}/o.parquet'").fetchall()
        assert got == [(7, "b", None)], got
        assert report == {"blank": ["new_only"], "dropped": ["ES_Short"]}, report
        conform(tmp / "s.parquet", tmp / "t.parquet", tmp / "c.parquet", {},
                {"ES_Grade": "lpad(ID, 2, '0')"})
        got = con.execute(f"SELECT ES_Grade FROM '{tmp}/c.parquet'").fetchall()
        assert got == [("07",)], got
        print("OK: history mapping holds")
