#!/usr/bin/env python3
"""tools/thumbnails.py frames every thumbnail 3:2 and picks the skill's strategy.

Offline: the checks cover the framing arithmetic and the strategy rules, not
the renderer.

Run: python3 tests/test_thumbnails.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import thumbnails as t  # noqa: E402


def aspect(bbox):
    return (t.mx(bbox[2]) - t.mx(bbox[0])) / (t.my(bbox[3]) - t.my(bbox[1]))


def main() -> int:
    # Philadelphia's extent is taller than 3:2, so frame() widens it.
    city = [-75.2803, 39.8675, -74.9557, 40.1379]
    box, fill = t.frame(city)
    assert abs(aspect(box) - 1.5) < 1e-6, aspect(box)
    assert box[0] < city[0] and box[2] > city[2] and 0.4 <= fill <= 1, (box, fill)

    # A wide strip is heightened, and MAX_CONTEXT caps how far.
    box, fill = t.frame([-75.3, 39.95, -74.9, 39.96])
    assert aspect(box) > 1.5 and abs(fill - 1 / t.MAX_CONTEXT) < 1e-6, (aspect(box), fill)

    # A single point gets a 1 km floor, not a zero-area frame.
    box, _ = t.frame([-75.16, 39.95, -75.16, 39.95])
    assert t.mx(box[2]) - t.mx(box[0]) > 1000, box

    box = t.window(-75.16, 39.95, 15)
    assert abs(aspect(box) - 1.5) < 1e-6 and box[0] < -75.16 < box[2], box

    cases = {
        ("council_districts_2016", "polygon", 10): "A",
        ("political_divisions", "polygon", 1703): "A",   # boundary name
        ("historic_streams_poly", "polygon", 1): "A",
        ("historic_streams_arc", "line", 746): "A",
        ("bike_network", "line", 5284): "B",
        ("landmark_points", "point", 1147): "B",
        ("dor_parcel", "polygon", 608191): "B",
    }
    for args, want in cases.items():
        got = t.strategy(*args)
        assert got == want, f"strategy{args} = {got}, want {want}"

    print("OK: thumbnail framing and strategy hold")
    return 0


if __name__ == "__main__":
    sys.exit(main())
