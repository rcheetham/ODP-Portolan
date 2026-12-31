"""Write a COPC file from chunks that are already compressed, one chunk per node.

The layout is https://copc.io. The projection is a VLR before the points, because
QGIS and other readers do not look for it after the points.
"""
from __future__ import annotations

import struct
from pathlib import Path

import lazrs

HEADER = 375
NAMES = b"odp-portolan tools/lidar"


def vlr(user: bytes, record: int, data: bytes, text: bytes) -> bytes:
    return struct.pack("<H16sHH32s", 0, user, record, len(data), text) + data


class Writer:
    """``add`` appends a node. ``close`` writes the chunk table, the tree and the header."""

    def __init__(self, path: Path, *, wkt: str, scale: float, offset, center, half: float, spacing: float,
                 page_level: int, encoding: int):
        self.file = path.open("w+b")
        self.wkt, self.scale, self.offset, self.encoding = wkt.encode() + b"\0", scale, offset, encoding
        self.center, self.half, self.spacing, self.page_level = center, half, spacing, page_level
        self.laz = lazrs.LazVlr.new_for_compression(6, 0, True)
        self.start = HEADER + len(self._vlrs(0, 0, (0.0, 0.0)))
        self.file.write(bytes(self.start + 8))  # the header and the place of the chunk table
        self.chunks: list[tuple[int, int]] = []
        self.nodes: dict[tuple, tuple[int, int, int]] = {}

    def _vlrs(self, root: int, size: int, gps) -> bytes:
        info = struct.pack("<5d2Q2d88x", *self.center, self.half, self.spacing, root, size, *gps)
        return (vlr(b"copc", 1, info, b"COPC info VLR")
                + vlr(b"laszip encoded", 22204, bytes(self.laz.record_data()), b"laszip variable chunks")
                + vlr(b"LASF_Projection", 2112, self.wkt, b"WKT"))

    def add(self, key: tuple, count: int, data: bytes) -> None:
        if key in self.nodes:
            raise RuntimeError(f"node {key} is already in the file")
        self.nodes[key] = (self.file.tell(), len(data), count)
        self.chunks.append((count, len(data)))
        self.file.write(data)

    def close(self, *, low, high, gps, returns, created: tuple[int, int]) -> None:
        f = self.file
        table = f.tell()
        lazrs.write_chunk_table(f, self.chunks, self.laz)
        evlr = f.tell()
        pages: dict[tuple, list] = {}
        for key in sorted(self.nodes):
            up = key[0] - self.page_level
            pages.setdefault((self.page_level, *(k >> up for k in key[1:])) if up >= 0 else (), []).append(key)
        at, places = evlr + 60, {}
        for page in sorted(p for p in pages if p):
            places[page] = (at, 32 * len(pages[page]))
            at += 32 * len(pages[page])
        body = bytearray()
        for page in places:
            for key in pages[page]:
                body += struct.pack("<4iQ2i", *key, *self.nodes[key])
        root = at
        for key in pages.get((), []):
            body += struct.pack("<4iQ2i", *key, *self.nodes[key])
        for page, (where, size) in places.items():
            body += struct.pack("<4iQ2i", *page, where, size, -1)
        root_size = evlr + 60 + len(body) - root
        f.write(struct.pack("<H16sHQ32s", 0, b"copc", 1000, len(body), b"EPT Hierarchy") + body)
        points = sum(c for c, _ in self.chunks)
        f.seek(0)
        f.write(struct.pack("<4sHH16sBB32s32sHHHIIBHI5I", b"LASF", 0, self.encoding | 16, bytes(16), 1, 4,
                            b"", NAMES, *created, HEADER, self.start, 3, 6 | 128, 30, 0, 0, 0, 0, 0, 0))
        f.write(struct.pack("<3d3d", *[self.scale] * 3, *self.offset))
        f.write(struct.pack("<6d", high[0], low[0], high[1], low[1], high[2], low[2]))
        f.write(struct.pack("<QQIQ15Q", 0, evlr, 1, points, *returns))
        assert f.tell() == HEADER
        f.write(self._vlrs(root, root_size, gps))
        assert f.tell() == self.start
        f.write(struct.pack("<q", table))
        f.close()
