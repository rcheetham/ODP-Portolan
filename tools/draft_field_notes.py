#!/usr/bin/env python3
"""Draft the measured part of a collection's AGENTS.md field notes.

For each collection the script reads the published file over HTTP with
DuckDB and writes a draft block:

- "Schema & field notes": one bullet per column, with what the data shows.
  A column that is null or constant on every row says so. A low-cardinality
  column lists its common values. A number or date column gives its range.
- "Data quality & usage notes": geometry types and rows without geometry.
- "Example queries": up to two queries, built from the measured columns.

A draft is a start, not a field note. Read it, add what each column means
(the City definition is in `table:columns`), and delete what does not help.
Every statement in the draft is measured, so an edit only adds or removes.

The wording keeps to the docs gates. It writes years, not dates, and no row
counts or percentages. A value that equals a row count of the collection is
left out.

    python3 tools/draft_field_notes.py --out drafts.md a b c
    python3 tools/draft_field_notes.py --splice drafts.md     # write into AGENTS.md

--splice inserts each block before "## Versions" of its AGENTS.md and refuses
a guide that already has "## Schema".
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from stac_versions import rel  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog"
BASE = "https://data.source.coop/opendataphilly/odp-portolan"
HEAD = ("INSTALL spatial; LOAD spatial;\nINSTALL httpfs; LOAD httpfs;\n"
        "SET VARIABLE base = 'https://data.source.coop/opendataphilly/odp-portolan';\n\n")
FEW = 12  # at most this many distinct values: list the common ones
ROW_IDS = {"objectid", "objectid_1", "fid", "cartodb_id", "ogc_fid", "gid"}
SOURCE_GEOMETRY = re.compile(r"^(shape_*(area|length|len|leng)|st_(area|length)\(shape\))$", re.I)
CITY_HALL = (-75.1636, 39.9526)
NEAR = (-75.1695, 39.9481, -75.1577, 39.9571)  # City Hall, plus or minus 500 m


def counts_of(doc: dict) -> set[int]:
    """The row counts this collection records. The number gate rejects them in its guide."""
    found: set[int] = set()

    def walk(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if key in ("table:row_count", "geoparquet:feature_count") and isinstance(value, int):
                    found.add(value)
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
    walk(doc)
    return {c for c in found if c >= 100}


def code(value, banned: set[int]) -> str | None:
    """`value` as inline code, or None when the docs gates would reject it."""
    text = str(value).strip()
    if isinstance(value, float):
        text = f"{value:.6g}" if abs(value) < 1e6 else str(round(value))
    if not text or len(text) > 40 or "`" in text or "\n" in text:
        return None
    if re.search(r"(?:19|20)\d\d-\d\d-\d\d|\d,\d{3}|%", text):
        return None
    if any(int(n) in banned for n in re.findall(r"\d+", text)):
        return None
    return f"`{text}`"


def join_or(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " or " + items[-1]


def measure(con, url: str) -> tuple[int, list[dict], dict]:
    con.execute(f"CREATE OR REPLACE TEMP TABLE t AS SELECT * FROM read_parquet('{url}')")
    rows = con.execute("SELECT count(*) FROM t").fetchone()[0]
    cols = []
    names = con.execute("SELECT column_name, column_type FROM (DESCRIBE t)").fetchall()
    for name, kind in names:
        if name in ("geometry", "bbox"):
            continue
        q = f'"{name}"'
        nulls, distinct = con.execute(
            f"SELECT count(*) - count({q}), count(DISTINCT {q}) FROM t").fetchone()
        col = {"name": name, "kind": kind, "nulls": nulls, "distinct": distinct}
        if distinct and any(k in kind for k in ("INT", "DOUBLE", "FLOAT", "DECIMAL", "DATE", "TIMESTAMP")):
            col["min"], col["max"] = con.execute(f"SELECT min({q}), max({q}) FROM t").fetchone()
        if distinct:
            col["top"] = con.execute(
                f"SELECT {q}, count(*) FROM t WHERE {q} IS NOT NULL GROUP BY 1 "
                f"ORDER BY 2 DESC, 1 LIMIT 4").fetchall()
        cols.append(col)
    geo = {}
    if any(n == "geometry" for n, _ in names):
        geo["types"] = con.execute(
            "SELECT ST_GeometryType(geometry)::VARCHAR, count(*) FROM t "
            "WHERE geometry IS NOT NULL AND NOT ST_IsEmpty(geometry) GROUP BY 1 ORDER BY 2 DESC").fetchall()
        geo["missing"] = con.execute(
            "SELECT count(*) FROM t WHERE geometry IS NULL OR ST_IsEmpty(geometry)").fetchone()[0]
        geo["city_hall"] = con.execute(
            f"SELECT count(*) FROM t WHERE ST_Contains(geometry, ST_Point{CITY_HALL})").fetchone()[0]
    return rows, cols, geo


def share(n: int, rows: int) -> str:
    if n == rows:
        return "every row"
    if n * 2 > rows:
        return "most rows"
    return "some rows"


def bullet(col: dict, rows: int, banned: set[int]) -> str:
    name, nulls, distinct = col["name"], col["nulls"], col["distinct"]
    head = f"- `{name}` — "
    if name.lower() in ROW_IDS:
        return head + "a row id from the source. It is not stable across versions."
    if SOURCE_GEOMETRY.match(name):
        return head + ("computed by the source in its own coordinate system. The units are not "
                       "stated. Measure the geometry instead.")
    if distinct == 0:
        return head + "null on every row."
    parts = []
    top = col.get("top", [])
    if distinct == 1:
        value = code(top[0][0], banned)
        parts.append(f"{value} on every row that has a value." if nulls and value
                     else f"{value} on every row." if value else "one value on every row.")
    elif distinct == rows - nulls and "VARCHAR" in col["kind"] or (
            distinct == rows and "INT" in col["kind"]):
        sample = code(top[0][0], banned)
        parts.append("unique on every row" + (f", such as {sample}." if sample else "."))
    elif "DATE" in col["kind"] or "TIMESTAMP" in col["kind"]:
        lo, hi = col["min"].year, col["max"].year
        parts.append(f"from {lo} to {hi}." if lo != hi else f"in {lo} on every row.")
    elif "min" in col and col["min"] == col["max"]:
        value = code(col["min"], banned)
        parts.append(f"{value} on every row that has a value." if value else "one value.")
    elif "min" in col and distinct > FEW:
        lo, hi = code(col["min"], banned), code(col["max"], banned)
        parts.append(f"from {lo} to {hi}." if lo and hi else "a number.")
    else:
        values = [v for v in (code(v, banned) for v, _ in top[:3]) if v]
        if values:
            parts.append(("one of " if distinct <= len(values) else "such as ") + join_or(values) + ".")
            if top[0][1] * 2 > rows - nulls and distinct > 1 and code(top[0][0], banned):
                parts.append(f"{code(top[0][0], banned)} is most rows.")
    if nulls and distinct:
        parts.append(f"Null on {share(nulls, rows)}.")
    return head + " ".join(parts)


def bullets(cols: list[dict], rows: int, banned: set[int]) -> list[str]:
    """One bullet per informative column, then one bullet per group of the rest."""
    def names(group):
        return ", ".join(f"`{c['name']}`" for c in group)
    ids = [c for c in cols if c["name"].lower() in ROW_IDS]
    shape = [c for c in cols if SOURCE_GEOMETRY.match(c["name"])]
    empty = [c for c in cols if c["distinct"] == 0 and c not in ids + shape]
    same = [c for c in cols if c["distinct"] == 1 and not c["nulls"] and c not in ids + shape]
    out = [bullet(c, rows, banned) for c in cols if c not in ids + shape + empty + same]
    if len(same) == 1:
        out.append(bullet(same[0], rows, banned))
    elif same:
        out.append(f"- {names(same)} — each holds one value on every row, so they carry no information.")
    if empty:
        out.append(f"- {names(empty)} — null on every row.")
    if shape:
        out.append(f"- {names(shape)} — computed by the source in its own coordinate system. "
                   "The units are not stated. Measure the geometry instead.")
    if ids:
        out.append(f"- {names(ids)} — row ids from the source. They are not stable across versions.")
    return out


def queries(cid: str, path: str, cols: list[dict], rows: int, geo: dict) -> list[tuple[str, str]]:
    src = f"read_parquet(getvariable('base') || '/{path}')"
    out = []
    groups = [c for c in cols if 2 <= c["distinct"] <= 30 and "VARCHAR" in c["kind"]
              and c["name"].lower() not in ROW_IDS]
    if groups:
        g = max(groups, key=lambda c: (c["nulls"] == 0, -abs(c["distinct"] - 8)))["name"]
        out.append((f"Rows per `{g}`:",
                    f'SELECT "{g}", count(*) AS n\nFROM {src}\nGROUP BY 1 ORDER BY 2 DESC;'))
    if geo.get("city_hall"):
        keep = ", ".join(f'"{c["name"]}"' for c in cols if c["distinct"] > 1
                         and c["name"].lower() not in ROW_IDS
                         and not SOURCE_GEOMETRY.match(c["name"]))[:200].rsplit(",", 1)[0] or "*"
        out.append(("The features that cover City Hall:",
                    f"SELECT {keep}\nFROM {src}\n"
                    f"WHERE ST_Contains(geometry, ST_Point{CITY_HALL});"))
    elif geo.get("types"):
        out.append(("The features in a box of about one kilometre around City Hall:",
                    f"SELECT count(*) AS n\nFROM {src}\n"
                    f"WHERE ST_Intersects(geometry, ST_MakeEnvelope{NEAR});"))
    return out


def draft(con, cid: str) -> tuple[str, str]:
    folder = rel(CATALOG, cid)
    doc = json.loads((CATALOG / folder / "collection.json").read_text(encoding="utf-8"))
    banned = counts_of(doc)
    years = sorted(k.rsplit("-", 1)[1] for k in doc["assets"] if re.fullmatch(rf"{cid}-\d{{4}}", k))
    path = f"{folder}/year={years[-2] if len(years) > 1 else years[-1]}/{cid}.parquet" if years \
        else f"{folder}/{cid}.parquet"
    rows, cols, geo = measure(con, f"{BASE}/{path}")
    defined = {c["name"]: c.get("description") for c in doc.get("table:columns", [])}

    lines = [f"=== {cid}", "## Schema & field notes", ""]
    if any(defined.values()):
        lines += ["The City's definition of each column is its `description` in `table:columns` "
                  "in `collection.json`, from the [City metadata catalog](https://metadata.phila.gov/).", ""]
    lines += bullets(cols, rows, banned)
    lines += ["", "## Data quality & usage notes", ""]
    if geo.get("types"):
        kinds = [k.replace("MULTI", "multi").lower() for k, _ in geo["types"]]
        lines.append(f"The geometry is {join_or(kinds)}.")
        if geo["missing"]:
            lines.append(f"{share(geo['missing'], rows).capitalize()} have no geometry.")
    else:
        lines.append("The table has no geometry.")
    lines += ["", "## Example queries", ""]
    for text, sql in queries(cid, path, cols, rows, geo):
        lines += [text, "", "```sql", HEAD + sql, "```", ""]

    # The review sheet: the City definitions beside the measured bullets.
    review = [f"=== {cid}  ({rows} rows, path {path})"]
    review += [f"  {c['name']}: {defined.get(c['name']) or '-'}" for c in cols if defined.get(c["name"])]
    return "\n".join(lines).rstrip() + "\n", "\n".join(review)


def splice(blocks: Path) -> None:
    for block in re.split(r"^=== ", blocks.read_text(encoding="utf-8"), flags=re.M)[1:]:
        cid, body = block.split("\n", 1)
        guide = CATALOG / rel(CATALOG, cid.strip()) / "AGENTS.md"
        text = guide.read_text(encoding="utf-8")
        if "## Schema" in text:
            sys.exit(f"{guide}: already has field notes")
        i = text.index("## Versions")
        guide.write_text(text[:i] + body.strip() + "\n\n" + text[i:], encoding="utf-8", newline="\n")
        print("spliced", cid.strip())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("collections", nargs="*")
    parser.add_argument("--out", type=Path, help="write the drafts here")
    parser.add_argument("--review", type=Path, help="write the City definitions here")
    parser.add_argument("--splice", type=Path, help="insert the blocks of this file")
    args = parser.parse_args()
    if args.splice:
        splice(args.splice)
        return 0
    import duckdb
    con = duckdb.connect()
    con.execute("INSTALL spatial; LOAD spatial; INSTALL httpfs; LOAD httpfs;")
    drafts, reviews = [], []
    for cid in args.collections:
        try:
            d, r = draft(con, cid)
        except Exception as exc:  # one bad file must not lose the other drafts
            print(f"FAIL {cid}: {exc}", file=sys.stderr)
            continue
        drafts.append(d)
        reviews.append(r)
        print("drafted", cid, file=sys.stderr)
    text = "\n".join(drafts)
    if args.out:
        args.out.write_text(text, encoding="utf-8", newline="\n")
    else:
        print(text)
    if args.review:
        args.review.write_text("\n\n".join(reviews), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
