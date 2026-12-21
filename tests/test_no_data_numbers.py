#!/usr/bin/env python3
"""The docs quote no counts or percentages measured from the data.

The data changes on every refresh, so a count or a percentage in the docs
goes stale. The docs describe what the data holds and give queries. The
current row count is `table:row_count` in each `collection.json`.

This gate reads the documents in tests/doc_corpus.py: the repository README
and AGENTS.md, every Markdown file under catalog/, and the description of
the root Catalog and of every Collection. It fails on:

- a thousands-separated number (608,085) or a percentage (94%)
- a row count or geometry count that a collection.json records for any
  version, with or without separators, from 100 up. This catches a count
  copied from the data even when it is small ("195 overlays").

A document in a collection folder is checked against the counts of that
collection only. A copied count comes from the collection it describes, and
the counts of 500 other collections match ordinary numbers, such as a code
section `9-203`, by chance. The catalog-wide documents (the repository and
topic README.md and AGENTS.md, and catalog.json) describe many collections.
They are checked against every count, except in inline code.

It cannot recognise every count, such as "39 rows", so review those by hand.
ALLOWED lists the few numbers that are configuration, not data.

Run: python3 tests/test_no_data_numbers.py
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from doc_corpus import CATALOG, ROOT, documents  # noqa: E402

PATTERN = re.compile(r"(?<![\w.])\d{1,3}(?:,\d{3})+(?:\.\d+)?(?!\w)|\d+(?:\.\d+)?%")
COUNT_KEYS = ("table:row_count", "geoparquet:feature_count",
              "odp:repaired_geometries", "odp:null_geometries",
              "odp:emptied_geometries")
SMALLEST = 100

# Configuration and definitions, not measurements of the data.
ALLOWED = {
    "200,000",  # tippecanoe's per-tile feature limit
    "150",  # li_building_footprints: the City's smallest captured footprint, in square feet
    "360",  # "Philly Stat 360", a dashboard name, not a count
}
# In a catalog-wide document, inline code holds identifiers such as `9-203(7)`.
INLINE_CODE = re.compile(r"`[^`\n]*`")


def recorded_counts(doc: dict) -> set[int]:
    """Every count one collection.json records, at any level, for any version."""
    counts: set[int] = set()

    def walk(node) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                if key in COUNT_KEYS and isinstance(value, int):
                    counts.add(value)
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(doc)
    # shortcut: a count from 1900 to 2100 reads as a year ("since 2014"), so it is not
    # matched. A copied count in that range passes. Review those by hand.
    return {c for c in counts if c >= SMALLEST and not 1900 <= c <= 2100}


def count_pattern(counts: set[int]) -> re.Pattern:
    forms = sorted({f"{c:,}" for c in counts} | {str(c) for c in counts},
                   key=len, reverse=True)
    # "100-year" names a flood return period, not a count.
    return re.compile(r"(?<![\w.,])(?:" + "|".join(map(re.escape, forms)) + r")(?![\w,]|-year)")


errors = []
docs = documents()
own = {p.parent: recorded_counts(json.loads(p.read_text()))
       for p in CATALOG.glob("**/collection.json")}
everything = set().union(*own.values())
patterns: dict = {}

for path, prose in docs:
    hits = [m for m in PATTERN.finditer(prose) if m.group(0) not in ALLOWED]
    counts = own.get(path.parent, everything)
    key = frozenset(counts)
    if key not in patterns:
        patterns[key] = count_pattern(counts) if counts else None
    copied = patterns[key]
    if copied:
        # Only a catalog-wide document skips inline code.
        code = [] if path.parent in own else [c.span() for c in INLINE_CODE.finditer(prose)]
        hits += [m for m in copied.finditer(prose) if m.group(0) not in ALLOWED
                 and not any(h.start() == m.start() for h in hits)
                 and not any(a <= m.start() < b for a, b in code)]
    for match in sorted(hits, key=lambda m: m.start()):
        line = prose[:match.start()].count("\n") + 1
        errors.append(f"{path.relative_to(ROOT)}:{line}: {match.group(0)}")

if errors:
    print("\n".join(f"error  data number in the docs: {e}" for e in errors))
    raise SystemExit(1)
print(f"OK: no data counts or percentages in {len(docs)} document(s)")
