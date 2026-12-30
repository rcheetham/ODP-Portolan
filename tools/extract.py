#!/usr/bin/env python3
"""Extract one collection from its ArcGIS service into a GeoParquet file.

The steps repeat the processing the catalog first shipped with, so a refresh
produces the same shape of file:

1. ``portolan extract arcgis --raw --output-crs EPSG:4326``, or
   ``gpio extract carto`` for an entry with ``"source": "carto"``, or a download
   and ``gpio convert geoparquet`` for ``"source": "file"``. The published
   files are CRS84, so the refresh writes CRS84 too. The table service goes
   through ``arcgis.fetch_table`` instead (portolan-cli#812).
2. Repair invalid geometries with ``shapely.make_valid`` and its default
   ``linework`` method, as the 2026-08-26 extract did. It repaired 4 in
   dor_parcel, 29 in land_use and 21 in zoning_overlays. The ``structure``
   method gives the same shapes with different vertex order, so every
   unchanged source would hash as changed.
3. ``gpio sort hilbert`` on every spatial collection, so row groups carry
   spatial locality and DuckDB can skip them on a bbox filter.
4. Check the row count against the service's ``returnCountOnly``, read
   before and after the extract. A count that moved during the extract
   means the publisher was mid-edit, and the extract is refused.

``content_hash`` is an order-independent hash over every row. Two extracts
of unchanged source data hash the same even when the service returns rows in
a different order, which is how the refresh skips a no-op version.

    python3 tools/extract.py dor_parcel /tmp/out/dor_parcel.parquet
"""
from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from arcgis import CARTO_SQL, fetch_table, folder_files, future_cutoff, get_json, layer_url, load_sources, nonempty, probe  # noqa: E402
from stac_versions import NULL_YEAR, multihash  # noqa: E402


EXTRACT_ATTEMPTS = 3
RETRY_PAUSE = 60


@dataclass(frozen=True)
class ExtractResult:
    rows: int
    repaired: int
    null_geometries: int
    content_hash: str
    emptied_geometries: int = 0


def tool(name: str) -> str:
    """A console script from this interpreter's environment, else from PATH."""
    local = Path(sys.executable).parent / name
    if local.exists():
        return str(local)
    found = shutil.which(name)
    if found is None:
        sys.exit(f"{name} is not installed; see tools/requirements-refresh.txt")
    return found


def run(args: list[str]) -> None:
    proc = subprocess.run(args, capture_output=True, text=True)
    if proc.returncode != 0:
        tail = (proc.stdout + proc.stderr).strip().splitlines()[-15:]
        raise RuntimeError(f"{args[0]} failed:\n" + "\n".join(tail))


def extract_layer(url: str, workdir: Path) -> Path:
    """Run portolan's raw ArcGIS extract and return the one Parquet it wrote.

    ArcGIS Online sometimes rejects one page of a long extract with "Error
    400 - Cannot perform query" while the city republishes the layer. That
    stopped a 608,085-row dor_parcel extract at offset 54,000. The extract
    is retried from the start, up to EXTRACT_ATTEMPTS times.
    """
    import time

    # A MapServer can hold several layers. --layers keeps the extract to one.
    service, layer = url.rsplit("/", 1)
    for attempt in range(1, EXTRACT_ATTEMPTS + 1):
        out = workdir / f"extract-{attempt}"
        try:
            run([
                tool("portolan"), "extract", "arcgis", "--auto", "--raw", "--layers", layer,
                "--output-crs", "EPSG:4326", service, str(out),
            ])
            break
        except RuntimeError as exc:
            if attempt == EXTRACT_ATTEMPTS:
                raise
            print(f"  extract attempt {attempt} failed, retrying in "
                  f"{RETRY_PAUSE}s: {str(exc).splitlines()[-1]}", flush=True)
            time.sleep(RETRY_PAUSE)
    files = [p for p in out.rglob("*.parquet") if ".portolan" not in p.parts]
    if len(files) != 1:
        raise RuntimeError(f"expected one parquet from {service}, got {files}")
    return files[0]


def repair_geometries(path: Path, envelope: list[float] | None = None) -> tuple[int, int, int]:
    """Make every invalid geometry valid, in place. Returns (repaired, nulls, emptied).

    A point at exactly 0,0, or a geometry outside ``envelope`` (the
    collection's ``envelope`` in sources.json), is a failed geocode. Its
    geometry becomes null and its attributes, the City's coordinate
    columns included, stay as the City sent them. ``nulls`` counts the
    source's own null geometries, before these are emptied.

    The bbox covering column is recomputed for changed rows, because
    make_valid can drop a collapsed part and shrink the extent.
    """
    import numpy as np
    import pyarrow as pa
    import pyarrow.parquet as pq
    import shapely

    table = pq.read_table(path)
    geoms = shapely.from_wkb(table.column("geometry").to_numpy(zero_copy_only=False))
    missing = shapely.is_missing(geoms)
    nulls = int(np.asarray(missing).sum())
    invalid = ~missing & ~shapely.is_valid(geoms)
    count = int(invalid.sum())
    bounds = shapely.bounds(geoms)
    bad = ~missing & (bounds == 0).all(axis=1) & (shapely.get_type_id(geoms) == 0)
    if envelope:
        xmin, ymin, xmax, ymax = envelope
        bad |= ~missing & ((bounds[:, 0] < xmin) | (bounds[:, 1] < ymin)
                           | (bounds[:, 2] > xmax) | (bounds[:, 3] > ymax))
    emptied = int(bad.sum())
    if count or emptied:
        geoms[invalid] = shapely.make_valid(geoms[invalid])
        geoms[bad] = None
        missing = missing | bad
        changed = invalid | bad
        wkb = shapely.to_wkb(geoms, flavor="iso")
        index = table.schema.get_field_index("geometry")
        table = table.set_column(
            index, table.schema.field(index), pa.array(wkb, pa.binary())
        )
        if "bbox" in table.column_names:
            bounds = shapely.bounds(geoms)
            old = table.column("bbox").combine_chunks()
            names = ["xmin", "ymin", "xmax", "ymax"]
            columns = []
            for i, name in enumerate(names):
                values = old.field(name).to_numpy(zero_copy_only=False).copy()
                values[changed] = bounds[changed, i]
                columns.append(pa.array(values, pa.float64()))
            fixed = pa.StructArray.from_arrays(columns, names, mask=pa.array(missing))
            index = table.schema.get_field_index("bbox")
            table = table.set_column(index, table.schema.field(index), fixed)
        meta = dict(table.schema.metadata or {})
        if b"geo" in meta:
            # The file bbox is the collection extent's source, so it shrinks too.
            geo = json.loads(meta[b"geo"])
            kept = shapely.bounds(geoms[~missing])
            geo["columns"]["geometry"]["bbox"] = (
                [float(kept[:, 0].min()), float(kept[:, 1].min()),
                 float(kept[:, 2].max()), float(kept[:, 3].max())] if len(kept) else [])
            meta[b"geo"] = json.dumps(geo).encode()
            table = table.replace_schema_metadata(meta)
        pq.write_table(table, path, compression="zstd")
    return count, nulls, emptied


def hilbert_sort(src: Path, dst: Path, *options: str) -> None:
    run([tool("gpio"), "sort", "hilbert", str(src), str(dst), *options])


# The GeoParquet name of each shapely type id.
GEOMETRY_TYPES = ["Point", "LineString", "LinearRing", "Polygon", "MultiPoint", "MultiLineString",
                  "MultiPolygon", "GeometryCollection"]


# Row ids that the publisher renumbers when it reloads a table. They stay in
# the file but do not count as a change: a reload alone is not a new version.
VOLATILE = {"cartodb_id", "objectid"}
HASH_FORMAT = "v2:"  # a hash without this prefix still covers the VOLATILE columns


def content_hash(path: Path, legacy: bool = False) -> str:
    """An order-independent hash of every row, as a decimal string.

    The VOLATILE id columns are left out. ``legacy`` gives the hash of
    every column, which versions recorded before ``HASH_FORMAT`` carry.

    The sum of per-row hashes ignores order and, unlike XOR, does not cancel
    a duplicated row.

    Geometry is hashed after ``ST_Normalize``. Two repairs of one invalid
    polygon give the same shape with a different vertex order: gpio 1.6
    repairs inside the ArcGIS extract with ``ST_MakeValid``, and the
    2026-08-26 extract repaired with shapely. Without normalising, the 29
    repaired land_use rows alone made an unchanged source look changed.
    """
    import duckdb
    import pyarrow.parquet as pq

    con = duckdb.connect()
    names = pq.ParquetFile(path).schema_arrow.names
    drop = [] if legacy else [n for n in names if n.lower() in VOLATILE]
    source = "read_parquet(?)"
    if drop:
        source = f"(SELECT * EXCLUDE ({', '.join(chr(34) + n + chr(34) for n in drop)}) FROM {source})"
    if "geometry" in names:
        con.execute("INSTALL spatial; LOAD spatial;")
        source = (f"(SELECT * REPLACE (ST_AsWKB(ST_Normalize(geometry)) "
                  f"AS geometry) FROM {source})")
    value = con.execute(
        "SELECT sum(hash(t)::HUGEINT)::VARCHAR || ':' || count(*) "
        f"FROM {source} t",
        [str(path)],
    ).fetchone()[0]
    return value if legacy else HASH_FORMAT + value


def same_rows(path: Path, new_hash: str, stored: str | None) -> bool:
    """Whether the rows at ``path`` match a recorded version's hash."""
    if not stored:
        return False
    if path.suffix == ".tif" or stored.startswith(HASH_FORMAT):  # a raster's hash is its checksum
        return new_hash == stored
    return content_hash(path, legacy=True) == stored


def row_count(path: Path) -> int:
    import pyarrow.parquet as pq

    return pq.ParquetFile(path).metadata.num_rows


def year_filter(date_col: str, year: str, early_through: int | None = None) -> str:
    """The SQL condition for one year. It compares in the Carto session's time
    zone, as the probe's ``extract(year ...)`` does, so the counts agree. On
    ArcGIS it compares a text date such as ``2019-11-05``, as the probe does."""
    cut = future_cutoff()
    if year == NULL_YEAR:  # no date, or a date too far ahead (arcgis.FUTURE_DAYS)
        return f"({date_col} IS NULL OR {date_col} >= '{cut}')"
    end = min(f"{int(year) + 1}-01-01", cut)
    if early_through and int(year) == early_through:  # the year holds every earlier row too
        return f"{date_col} < '{end}'"
    return f"{date_col} >= '{year}-01-01' AND {date_col} < '{end}'"


def carto_count(table: str, where: str) -> int:
    return int(get_json(CARTO_SQL, {"q": f"SELECT count(*) AS n FROM {table} WHERE {where}"})["rows"][0]["n"])


def carto_types(table: str) -> dict:
    """The Arrow type of each column, from its Postgres type on Carto."""
    import pyarrow as pa

    pg = {"integer": pa.int32(), "bigint": pa.int64(), "smallint": pa.int16(),
          "numeric": pa.float64(), "double precision": pa.float64(), "real": pa.float32(),
          "boolean": pa.bool_(), "date": pa.date32(),
          "timestamp with time zone": pa.timestamp("us", "UTC"),
          "timestamp without time zone": pa.timestamp("us")}
    names = list(get_json(CARTO_SQL, {"q": f"SELECT * FROM {table} LIMIT 0"})["fields"])
    row = get_json(CARTO_SQL, {"q": "SELECT " + ", ".join(
        f"pg_typeof({n})::text AS {n}" for n in names) + f" FROM {table} LIMIT 1"})["rows"][0]
    # gpio turns the_geom into geometry and drops the Web Mercator copy.
    return {n: pg.get(row[n], pa.string()) for n in names if row[n] != "geometry"}


def cast_columns(path: Path, types: dict) -> None:
    """Give the file the same columns, order and types as every other year.

    gpio infers each column's type from the GeoJSON of one year, so a column
    with no values in one year would otherwise differ between partitions.
    """
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq

    table = pq.read_table(path)
    columns, fields = [], []
    for name, kind in types.items():
        column = (pc.cast(table.column(name), kind) if name in table.column_names
                  else pa.nulls(table.num_rows, kind))
        columns.append(column)
        fields.append(pa.field(name, kind))
    for name in table.column_names:
        if name not in types:
            columns.append(table.column(name))
            fields.append(table.schema.field(name))
    schema = pa.schema(fields, metadata=table.schema.metadata)
    pq.write_table(pa.Table.from_arrays(columns, schema=schema), path, compression="zstd")


def fetch(url: str, workdir: Path) -> Path:
    """Download ``url`` into ``workdir``, keeping the extension of its path."""
    import urllib.parse
    import urllib.request

    suffix = Path(urllib.parse.urlparse(url).path).suffix.lower() or ".geojson"
    src = workdir / f"source{suffix}"
    import time

    for attempt in range(1, 4):  # the retries of arcgis.get_json
        try:
            with urllib.request.urlopen(url, timeout=600) as response, src.open("wb") as f:
                shutil.copyfileobj(response, f)
            return src
        except OSError:
            if attempt == 3:
                raise
            time.sleep(5 * attempt)


class RemoteFile(io.RawIOBase):
    """A file on a web server, read by byte range. ``zipfile`` can then open a remote ZIP."""

    def __init__(self, url: str) -> None:
        import urllib.request

        self.url, self.at = url, 0
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=60) as response:
            self.size = int(response.headers["Content-Length"])

    def seekable(self) -> bool:
        return True

    def readable(self) -> bool:
        return True

    def seek(self, offset: int, whence: int = 0) -> int:
        self.at = offset + (0, self.at, self.size)[whence]
        return self.at

    def tell(self) -> int:
        return self.at

    def readinto(self, buffer) -> int:
        import time
        import urllib.request

        end = min(self.at + len(buffer), self.size)
        if end <= self.at:
            return 0
        request = urllib.request.Request(self.url, headers={"Range": f"bytes={self.at}-{end - 1}"})
        for attempt in range(1, 4):  # the retries of fetch
            try:
                with urllib.request.urlopen(request, timeout=600) as response:
                    if response.status != 206:
                        raise RuntimeError(f"{self.url}: the server ignores byte ranges")
                    data = response.read()
                break
            except OSError:
                if attempt == 3:
                    raise
                time.sleep(5 * attempt)
        buffer[:len(data)] = data
        self.at += len(data)
        return len(data)


def fetch_members(url: str, pattern: str, folder: Path) -> None:
    """Unpack the files of a remote ZIP whose name matches ``pattern``. Download nothing else."""
    import zipfile

    with zipfile.ZipFile(io.BufferedReader(RemoteFile(url), 1 << 24)) as archive:
        names = [n for n in archive.namelist() if re.match(pattern, n.rsplit("/", 1)[-1])]
        if not names:
            raise RuntimeError(f"{url}: no file matches {pattern}")
        archive.extractall(folder, names)


def unzip_shapefile(src: Path, workdir: Path, member: str | None, crs: str | None) -> Path:
    """The shapefile or file geodatabase in a ZIP. Write a .prj from ``crs`` when the ZIP has none."""
    import zipfile

    folder = workdir / "unzipped"
    with zipfile.ZipFile(src) as archive:
        archive.extractall(folder)
    # Some publishers zip a zip for each layer. Open those too.
    while inner := sorted(folder.rglob("*.zip")):
        for z in inner:
            with zipfile.ZipFile(z) as archive:
                archive.extractall(z.with_suffix(""))
            z.unlink()
    shapes = sorted(folder.rglob("*.shp"))
    gdbs = sorted(folder.rglob("*.gdb"))
    if not shapes and len(gdbs) == 1:
        return gdbs[0]  # a file geodatabase; member names its layer
    if member:
        shapes = [s for s in shapes if s.name == member]
    if len(shapes) != 1:
        raise RuntimeError(f"{src.name}: expected one shapefile, found {[s.name for s in shapes]}; "
                           "set member in sources.json")
    prj = shapes[0].with_suffix(".prj")
    if not prj.exists():
        if not crs:
            raise RuntimeError(f"{shapes[0].name} has no .prj; set crs in sources.json")
        import pyproj
        prj.write_text(pyproj.CRS(crs).to_wkt("WKT1_ESRI"))
    return shapes[0]


def download_table(url: str, workdir: Path, out: Path, sheet: str | None = None) -> None:
    """Download one CSV or XLSX file and write it as Parquet, with no geometry."""
    import duckdb

    src = fetch(url, workdir)
    con = duckdb.connect()
    if src.suffix == ".xlsx":
        # read_xlsx guesses each type from the first rows. Read text, then let
        # read_csv set the types from every row, as for a CSV.
        con.execute("INSTALL excel; LOAD excel")
        csv = workdir / "sheet.csv"
        sheet_arg = f", sheet = '{sheet}'" if sheet else ""
        con.execute(f"COPY (SELECT * FROM read_xlsx('{src.as_posix()}', all_varchar = true{sheet_arg})) "
                    f"TO '{csv.as_posix()}' (HEADER)")
        src = csv
    # Every row sets the types, so a column that turns from digits to text
    # late in the file stays text.
    read = f"read_csv('{src.as_posix()}', sample_size = -1)"
    con.execute(f"COPY (SELECT * FROM {read}) TO '{out.as_posix()}' (FORMAT parquet, COMPRESSION zstd)")


def squash(name: str) -> str:
    """A column name without case or white space: "Year\nOpened" is "Year Opened"."""
    return "".join(name.lower().split())


def year_parts(spec: dict) -> list[dict]:
    """The source files of one year. Most years have one. ``parts`` lists several."""
    return spec.get("parts") or [spec]


def read_text(src: Path, encoding: str) -> None:
    """Rewrite a CSV as UTF-8 with LF line ends, which DuckDB reads without a guess."""
    text = src.read_bytes().decode(encoding)
    src.write_bytes(text.replace("\r\n", "\n").replace("\r", "\n").encode("utf-8"))


def download_year(entry: dict, year: str, workdir: Path, out: Path) -> None:
    """Write the file of one year as Parquet with exactly the columns of the entry.

    Every year of a collection needs one schema, and a publisher renames, adds
    and drops columns from one year to the next. ``columns`` maps each column
    to its DuckDB type. ``rename`` maps a source name to one of them. A file
    names in ``lacks`` the columns it does not have, which become null, in
    ``set`` the columns whose value it states wrong, and in ``null`` the mark
    it writes for no value. Any other difference stops the extract, so a
    change at the source is never silent.

    A file can also name its ``encoding`` if it is not UTF-8, in ``extra`` the
    columns to leave out, and in ``fix`` the rows with a known error. Each fix
    has a ``match`` and a ``set``, both by output column, and must match one row.

    ``dates`` lists the strptime formats of the DATE columns. ``money`` lists
    the columns that hold "$1,234.50", "(5.00)" for -5, or "-" for zero. ``point`` names the
    longitude and latitude columns, and its ``box`` is where a point can be.
    A row outside it keeps its attributes and gets no geometry.
    """
    import duckdb

    con = duckdb.connect()
    parts = year_parts(entry["files"][year])
    for number, spec in enumerate(parts):
        folder = workdir / f"part{number}"
        folder.mkdir(exist_ok=True)
        select, where = year_select(con, entry, year, spec, folder)
        verb = f"INSERT INTO rows {select}" if number else f"CREATE TABLE rows AS {select}"
        con.execute(f"{verb} FROM raw WHERE {where}")
    shape = ""
    if entry.get("point"):
        con.execute("INSTALL spatial; LOAD spatial")
        x, y = (quoted(entry["point"][k]) for k in ("x", "y"))
        west, south, east, north = entry["point"]["box"]
        shape = (f"CASE WHEN {x} BETWEEN {west} AND {east} AND {y} BETWEEN {south} AND {north} "
                 f"THEN ST_Point({x}, {y}) END AS geometry, ")
    con.execute(f"COPY (SELECT {shape}* FROM rows) TO '{out.as_posix()}' (FORMAT parquet, COMPRESSION zstd)")


def quoted(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def match_columns(names: list[str], entry: dict, year: str, spec: dict) -> dict[str, str]:
    """The source name of each column of the entry that one file has.

    A name that the entry does not know, or a missing column that the file
    does not list in ``lacks``, stops the extract.
    """
    renames = {squash(old): new for old, new in entry.get("rename", {}).items()}
    wanted = {squash(c): c for c in entry["columns"]}
    have: dict[str, str] = {}
    unknown = []
    for name in names:
        column = renames.get(squash(name)) or wanted.get(squash(name))
        if column is None or column in have:
            unknown.append(name)
        else:
            have[column] = name
    missing = [c for c in entry["columns"] if c not in have]
    if unknown or sorted(missing) != sorted(spec.get("lacks", [])):
        raise RuntimeError(f"{year}: unexpected column(s) {unknown}; missing column(s) {missing}, "
                           f"and sources.json lists {spec.get('lacks', [])}")
    return have


def shape_sources(spec: dict, workdir: Path) -> list[tuple[Path, list[str]]]:
    """Each shapefile or geodatabase of one year, with the layers to read from it."""
    import pyogrio

    if spec["url"].endswith("/"):
        found = []
        for number, url in enumerate(sorted(folder_files(spec["url"]))):
            tile = workdir / "tiles" / str(number)
            tile.mkdir(parents=True)
            src = unzip_shapefile(fetch(url, tile), tile, None, spec.get("crs"))
            found.append((src, [src.stem]))
        return found
    src = unzip_shapefile(fetch(spec["url"], workdir), workdir, spec.get("member"), spec.get("crs"))
    layers = [name for name, _ in pyogrio.list_layers(src)]
    if spec.get("member") in layers:
        layers = [spec["member"]]
    if len(layers) != 1 and not spec.get("tiles"):
        raise RuntimeError(f"{src.name} has {len(layers)} layers; set member or tiles in sources.json")
    return [(src, layers)]


def download_year_shapes(entry: dict, year: str, workdir: Path, out: Path) -> tuple[int, int]:
    """Write one year of a zipped shapefile or file geodatabase as GeoParquet.

    Each year gets exactly the columns of the entry, by the same ``rename``
    and ``lacks`` rules as ``download_year``. A year can name the ``member``
    to read and the ``crs`` of a shapefile without a .prj. ``tiles`` reads
    every layer of a geodatabase that has one layer for each map tile. A
    ``url`` that ends in ``/`` is a folder of zipped shapefiles, one for each
    map tile. ``where`` is an OGR SQL condition that selects rows by a source
    column.

    One year can hold gigabytes of vertices, so this function reads, projects
    and repairs one batch of rows at a time. Returns (repaired, nulls).
    """
    import numpy as np
    import pyarrow as pa
    import pyarrow.parquet as pq
    import pyogrio
    import pyogrio.raw
    import pyproj
    import shapely

    spec = entry["files"][year]
    sources = shape_sources(spec, workdir)
    kinds = {"INTEGER": pa.int32(), "BIGINT": pa.int64(), "DOUBLE": pa.float64(), "VARCHAR": pa.string()}
    box = pa.struct([(side, pa.float64()) for side in ("xmin", "ymin", "xmax", "ymax")])
    fields = [("geometry", pa.binary()), *((c, kinds[k]) for c, k in entry["columns"].items()), ("bbox", box)]
    repaired = nulls = 0
    only = f" WHERE {spec['where']}" if spec.get("where") else ""
    seen: set[str] = set()
    extent = np.array([np.inf, np.inf, -np.inf, -np.inf])
    with pq.ParquetWriter(out, pa.schema(fields), compression="zstd") as writer:
        for src, layers in sources:
            # One statement for every layer. To open the geodatabase again for each one takes hours.
            sql = " UNION ALL ".join(f'SELECT * FROM "{name}"{only}' for name in layers)
            with pyogrio.raw.open_arrow(src, sql=sql, sql_dialect="OGRSQL", batch_size=10_000,
                                        use_pyarrow=True) as (meta, reader):
                project = pyproj.Transformer.from_crs(pyproj.CRS(meta["crs"]).to_2d(), 4326, always_xy=True)
                shape = meta["geometry_name"] or "wkb_geometry"
                extra = (shape, meta["fid_column"] or "OGC_FID", *spec.get("extra", []))
                have = match_columns([n for n in reader.schema.names if n not in extra], entry, year, spec)
                for batch in reader:
                    if not batch.num_rows:
                        continue
                    geoms = shapely.force_2d(shapely.from_wkb(batch.column(shape).to_numpy(zero_copy_only=False)))
                    geoms = shapely.transform(geoms, lambda xy: np.column_stack(project.transform(xy[:, 0], xy[:, 1])))
                    missing = shapely.is_missing(geoms)
                    invalid = ~missing & ~shapely.is_valid(geoms)
                    geoms[invalid] = shapely.make_valid(geoms[invalid])
                    repaired, nulls = repaired + int(invalid.sum()), nulls + int(missing.sum())
                    seen |= {GEOMETRY_TYPES[i] for i in np.unique(shapely.get_type_id(geoms[~missing]))}
                    bounds = shapely.bounds(geoms)
                    if not missing.all():
                        extent[:2] = np.minimum(extent[:2], bounds[~missing, :2].min(axis=0))
                        extent[2:] = np.maximum(extent[2:], bounds[~missing, 2:].max(axis=0))
                    columns = [batch.column(have[c]).cast(kinds[k]) if c in have else pa.nulls(batch.num_rows, kinds[k])
                               for c, k in entry["columns"].items()]
                    boxes = pa.StructArray.from_arrays([pa.array(side) for side in bounds.T], fields=list(box),
                                                       mask=pa.array(missing))
                    wkb = pa.array(shapely.to_wkb(geoms, flavor="iso"), pa.binary())
                    writer.write_table(pa.Table.from_arrays([wkb, *columns, boxes], schema=pa.schema(fields)))
        geo = {"version": "1.1.0", "primary_column": "geometry", "columns": {"geometry": {
            "encoding": "WKB", "geometry_types": sorted(seen), "bbox": extent.tolist(),
            "covering": {"bbox": {side: ["bbox", side] for side in ("xmin", "ymin", "xmax", "ymax")}}}}}
        writer.add_key_value_metadata({"geo": json.dumps(geo)})
    return repaired, nulls


def year_select(con, entry: dict, year: str, spec: dict, workdir: Path) -> tuple[str, str]:
    """Load one source file as the table ``raw``. Returns its SELECT list and row filter."""
    src = fetch(spec["url"], workdir)
    if src.suffix == ".xlsx":
        con.execute("INSTALL excel; LOAD excel")
        sheet = f", sheet = '{spec['sheet']}'" if spec.get("sheet") else ""
        read = f"read_xlsx('{src.as_posix()}', header = true, all_varchar = true{sheet})"
    else:
        if spec.get("encoding"):
            read_text(src, spec["encoding"])
        read = f"read_csv('{src.as_posix()}', header = true, all_varchar = true)"
    con.execute(f"CREATE OR REPLACE TABLE raw AS SELECT * FROM {read}")
    names = [r[0] for r in con.execute("DESCRIBE raw").fetchall()]
    names = [n for n in names if n not in spec.get("extra", [])]

    have = match_columns(names, entry, year, spec)

    for fix in spec.get("fix", []):
        match = " AND ".join(f"trim({quoted(have[c])}) = ?" for c in fix["match"])
        found = con.execute(f"SELECT count(*) FROM raw WHERE {match}", list(fix["match"].values())).fetchone()[0]
        if found != 1:
            raise RuntimeError(f"{year}: the fix for {fix['match']} matches {found} rows, not 1")
        changes = ", ".join(f"{quoted(have[c])} = ?" for c in fix["set"])
        con.execute(f"UPDATE raw SET {changes} WHERE {match}",
                    [*fix["set"].values(), *fix["match"].values()])

    def cell(name: str) -> str:
        value = f"NULLIF(trim({quoted(name)}), '')"
        return f"NULLIF({value}, '{spec['null']}')" if "null" in spec else value

    def typed(column: str, kind: str, value: str) -> str:
        if kind == "DATE" and entry.get("dates"):
            value = f"strptime({value}, {entry['dates']})"  # a value in no format stops the extract
        elif column in entry.get("money", []):
            plain = f"replace(replace({value}, '$', ''), ',', '')"
            value = f"CASE {value} WHEN '-' THEN '0' ELSE regexp_replace({plain}, '^\\((.*)\\)$', '-\\1') END"
        return f"CAST({value} AS {kind}) AS {quoted(column)}"

    fixed = spec.get("set", {})
    select = [typed(column, kind, f"'{fixed[column]}'" if column in fixed
                    else cell(have[column]) if column in have else "NULL")
              for column, kind in entry["columns"].items()]
    filled = " OR ".join(f"NULLIF(trim({quoted(n)}), '') IS NOT NULL" for n in names)
    return f"SELECT {', '.join(select)}", filled


def download_file(url: str, workdir: Path, entry: dict | None = None) -> Path:
    """Download one GeoJSON file or zipped shapefile and convert it to GeoParquet."""
    import json

    import pyarrow.parquet as pq

    entry = entry or {}
    src = fetch(url, workdir)
    if src.suffix == ".zip":
        src = unzip_shapefile(src, workdir, entry.get("member"), entry.get("crs"))
    raw = workdir / "raw.parquet"
    layer = ["--layer", entry["member"]] if src.suffix == ".gdb" and entry.get("member") else []
    run([tool("gpio"), "convert", "geoparquet", str(src), str(raw), "--skip-hilbert", "--force-2d", *layer])
    # PASDA serves some files in Web Mercator, named in the GeoJSON "crs" member.
    crs = next(iter(json.loads(pq.read_schema(raw).metadata[b"geo"])["columns"].values())).get("crs")
    if crs and (crs.get("id") or {}).get("code") not in (4326, "CRS84"):
        projected = workdir / "projected.parquet"
        run([tool("gpio"), "convert", "reproject", str(raw), str(projected), "-d", "EPSG:4326"])
        raw = projected
    # GDAL names the geometry geom and adds a row number, OGC_FID. The other
    # sources write geometry and no row number.
    table = pq.read_table(raw)
    kept = table.schema.metadata
    geo = json.loads(kept[b"geo"])
    old = geo["primary_column"]
    geo["columns"] = {"geometry": geo["columns"].pop(old)}
    geo["primary_column"] = "geometry"
    table = table.drop_columns([c for c in ("OGC_FID",) if c in table.column_names])
    table = table.rename_columns(["geometry" if n == old else n for n in table.column_names])
    metadata = {**kept, b"geo": json.dumps(geo).encode()}  # rename_columns drops it
    pq.write_table(table.replace_schema_metadata(metadata), raw, compression="zstd")
    return raw


def make_cog(url: str, workdir: Path, out: Path, entry: dict) -> None:
    """Download one raster, or a ZIP that holds one, and write it as a COG.

    The COG has 512-pixel tiles, nearest-neighbour overviews and statistics
    in its header, as Portolan requires. A classified raster gets a color
    table from the ``classes`` of its sources.json entry. A raster of
    measurements names its ``nodata`` value there, and its overviews average
    the pixels. See ``stage_measurements``.

    ``stream`` names a member of the ZIP to read in place. A statewide raster
    of 1 meter pixels unpacks to more than the disk of the runner.
    ``cog_options`` replaces options of the COG driver. A classified raster
    also names its background value in ``nodata`` if the source sets none, and
    the code of its projection in ``crs`` if the source has the projection
    without a code.

    A ``url`` that ends in ``/`` is a folder of zipped rasters, one for each
    map tile. ``members`` is a pattern of file names in a ZIP. The refresh
    then downloads only those files. ``layer`` names a raster in a file
    geodatabase.
    """
    import zipfile

    import rasterio
    from rasterio.shutil import copy as rio_copy

    folder = workdir / "unzipped"
    if url.endswith("/"):
        src = join_tiles(url, workdir)
    elif entry.get("members"):
        fetch_members(url, entry["members"], folder)
        src = workdir / "source.zip"  # not on disk; its files are in the folder
    else:
        src = fetch(url, workdir)
    if entry.get("stream"):
        src = f"/vsizip/{repack_deflate64(src, workdir, entry['stream']).as_posix()}/{entry['stream']}"
    elif src.suffix == ".zip":
        if not entry.get("members"):
            with zipfile.ZipFile(src) as archive:
                archive.extractall(folder)
        # An ArcInfo grid is a folder that holds hdr.adf. A geodatabase is a folder. A GeoTIFF is one file.
        found = [p.parent for p in folder.rglob("hdr.adf")] + sorted(folder.rglob("*.gdb")) + sorted(
            p for p in folder.rglob("*") if p.suffix.lower() in (".tif", ".tiff"))
        if entry.get("member"):
            found = [p for p in found if p.name == entry["member"]]
        if len(found) != 1:
            raise RuntimeError(f"{src.name}: expected one raster, found {[p.name for p in found]}; "
                               "set member in sources.json")
        src = found[0]
        if entry.get("layer"):
            src = f'OpenFileGDB:"{src.as_posix()}":{entry["layer"]}'
        if ".gdb" in str(src):
            src = open_geodatabase(src, workdir)
    colors = {c["value"]: c["color_hint"] for c in entry.get("classes", []) if c.get("color_hint")}
    with rasterio.open(src) as raster:
        if raster.count != 1 and colors:
            raise RuntimeError(f"{src}: classes need a single-band raster")
        if colors:
            # A color table needs a writable GTiff, so stage one first.
            staged = workdir / "staged.tif"
            # NBITS: a source of 1-bit pixels becomes 8-bit, which every reader supports.
            nbits = {"NBITS": 8} if raster.tags(1, ns="IMAGE_STRUCTURE").get("NBITS") else {}
            rio_copy(raster, staged, driver="GTiff", TILED="YES", COMPRESS="DEFLATE",
                     BIGTIFF="IF_SAFER", NUM_THREADS="ALL_CPUS", **nbits)
            with rasterio.open(staged, "r+") as w:
                w.write_colormap(1, {v: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
                                     for v, h in colors.items()})
                if "nodata" in entry:
                    w.nodata = entry["nodata"]
                if entry.get("crs"):
                    named = rasterio.CRS.from_user_input(entry["crs"])
                    if w.crs != named:
                        raise RuntimeError(f"{src}: the projection is not {entry['crs']}")
                    w.crs = named
            src = staged
    if "nodata" in entry and not colors:
        src = stage_measurements(src, workdir, entry["nodata"], entry.get("overview_skip", []), entry.get("crs"))
    with rasterio.open(src) as raster:
        predictor = 3 if raster.dtypes[0].startswith("float") else 2
    options = {"BLOCKSIZE": 512, "COMPRESS": "DEFLATE", "PREDICTOR": predictor,
               "OVERVIEW_RESAMPLING": "NEAREST" if colors else "AVERAGE",
               "STATISTICS": "YES", "BIGTIFF": "IF_SAFER", "NUM_THREADS": "ALL_CPUS",
               **entry.get("cog_options", {})}
    rio_copy(src, out, driver="COG", **options)


def open_geodatabase(src: Path | str, workdir: Path) -> Path | str:
    """A source that rasterio can open, from a raster in a file geodatabase.

    The Linux wheel of rasterio has no OpenFileGDB driver. The Windows wheel
    has it. Without the driver, ``gdal_translate`` from the system package
    makes a GeoTIFF with the same pixels.
    """
    import rasterio

    with rasterio.Env() as env:
        if "OpenFileGDB" in env.drivers():
            return src
    out = workdir / "geodatabase.tif"
    subprocess.run(["gdal_translate", "-q", "-of", "GTiff", "-co", "TILED=YES", "-co", "COMPRESS=DEFLATE",
                    "-co", "BIGTIFF=YES", "-co", "NUM_THREADS=ALL_CPUS", str(src), str(out)], check=True)
    return out


def join_tiles(url: str, workdir: Path) -> Path:
    """One GeoTIFF from a folder of zipped rasters that share one grid of pixels."""
    import rasterio
    from rasterio.merge import merge

    tiles = []
    for number, link in enumerate(sorted(folder_files(url))):
        folder = workdir / "tiles" / str(number)
        folder.mkdir(parents=True)
        src = fetch(link, folder)
        tiles.append(f"/vsizip/{src.as_posix()}/{link.rsplit('/', 1)[1][:-4]}.tif")
    with rasterio.open(tiles[0]) as first:
        kind, (width, height), (left, top) = (first.crs, first.dtypes, first.nodata), first.res, first.transform * (0, 0)
    for tile in tiles:  # merge moves a tile that is off the grid, and says nothing
        with rasterio.open(tile) as raster:
            x, y = raster.transform * (0, 0)
            off = max(abs(v - round(v)) for v in ((x - left) / width, (y - top) / height))
            if (raster.crs, raster.dtypes, raster.nodata) != kind or raster.res != (width, height) or off > 1e-3:
                raise RuntimeError(f"{tile}: the tile does not match the first tile")
    out = workdir / "joined.tif"
    merge(tiles, dst_path=out, mem_limit=512, dst_kwds={
        "tiled": True, "blockxsize": 512, "blockysize": 512, "compress": "DEFLATE", "BIGTIFF": "YES"})
    shutil.rmtree(workdir / "tiles")
    return out


def repack_deflate64(src: Path, workdir: Path, member: str) -> Path:
    """A ZIP that GDAL can read in place, with ``member`` and its ``.ige``.

    Windows writes a ZIP member of more than 2 GB with Deflate64. GDAL has no
    seek points in Deflate64, so each jump starts again at the first byte.
    This streams the members once into a Deflate ZIP and never unpacks them to
    disk. A ZIP without Deflate64 returns as it is.
    """
    import struct
    import zipfile

    deflate64 = 9
    stem = member.rsplit(".", 1)[0]
    with zipfile.ZipFile(src) as archive:
        # An .ige file holds the pixels of an .img file of more than 2 GB.
        parts = [i for i in archive.infolist() if i.filename in (member, f"{stem}.ige")]
    if not any(i.compress_type == deflate64 for i in parts):
        return src
    import inflate64

    out = workdir / "repacked.zip"
    with open(src, "rb") as raw, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=1) as target:
        for part in parts:
            if part.compress_type != deflate64:
                with zipfile.ZipFile(src) as archive:
                    target.writestr(part.filename, archive.read(part))
                continue
            # The local header has its own name and extra lengths.
            raw.seek(part.header_offset)
            name, extra = struct.unpack("<HH", raw.read(30)[26:30])
            raw.seek(name + extra, 1)
            inflater, left = inflate64.Inflater(), part.compress_size
            info = zipfile.ZipInfo(part.filename, part.date_time)
            info.compress_type = zipfile.ZIP_DEFLATED
            with target.open(info, "w", force_zip64=True) as w:
                while left:
                    # Empty tiles can expand more than 1000 times, so 1 MB can fill the memory.
                    chunk = raw.read(min(left, 1 << 14))
                    if not chunk:
                        raise RuntimeError(f"{src.name}: {part.filename} is cut short")
                    left -= len(chunk)
                    w.write(inflater.inflate(chunk))
            if (info.file_size, info.CRC) != (part.file_size, part.CRC):
                raise RuntimeError(f"{src.name}: {part.filename} does not match its checksum")
    if src.parent == workdir:
        src.unlink()  # the runner has little disk
    return out


def stage_measurements(src: Path, workdir: Path, nodata: int, skip: list[int], crs: str | None = None) -> Path:
    """A copy of a one-band raster with ``nodata`` set and averaged overviews.

    Each pixel keeps its value. ``skip`` lists codes that are not measurements,
    such as 254 for an area that the producer did not process. An average must
    not include them, so the overviews come from a second copy that has nodata
    in their place. That copy has no color table, because GDAL averages the
    colors of a band that has one. The COG driver then uses the overviews of
    the first copy's ``.ovr`` file. A raster with no codes and no color table
    needs no second copy. The COG driver then makes the averages.

    A source with another nodata value gets ``nodata`` in those pixels.
    ``crs`` is the code of the horizontal projection. It replaces a projection
    without a code, or one that also names a vertical datum.
    """
    import numpy as np
    import pyproj
    import rasterio
    from rasterio.enums import Resampling

    staged, masked = workdir / "staged.tif", workdir / "masked.tif"
    with rasterio.open(src) as raster:
        if raster.count != 1:
            raise RuntimeError(f"{src}: nodata needs a single-band raster")
        projection = raster.crs
        if crs:
            projection = rasterio.CRS.from_user_input(crs)
            # The text of a projection varies between programs. Its coordinates do not.
            corner = raster.transform * (0, 0)
            moved = pyproj.Transformer.from_crs(
                pyproj.CRS(raster.crs.to_wkt()).to_2d(), crs, always_xy=True).transform(*corner)
            if max(abs(m - c) for m, c in zip(moved, corner)) > 1e-3:
                raise RuntimeError(f"{src}: the projection is not {crs}")
        try:
            colors = raster.colormap(1)
        except ValueError:
            colors = None
        other = raster.nodata is not None and raster.nodata != nodata
        shape = {"driver": "GTiff", "width": raster.width, "height": raster.height, "count": 1,
                 "dtype": raster.dtypes[0], "crs": projection, "transform": raster.transform,
                 "nodata": nodata, "tiled": True, "blockxsize": 512, "blockysize": 512,
                 "compress": "DEFLATE", "BIGTIFF": "IF_SAFER"}
        with contextlib.ExitStack() as files:
            a = files.enter_context(rasterio.open(staged, "w", **shape))
            b = files.enter_context(rasterio.open(masked, "w", **shape)) if skip or colors else None
            if colors:
                a.write_colormap(1, colors)
            for _, window in a.block_windows(1):
                pixels = raster.read(1, window=window)
                if other:
                    pixels[raster.read_masks(1, window=window) == 0] = nodata
                a.write(pixels, 1, window=window)
                if b:
                    b.write(np.where(np.isin(pixels, skip), nodata, pixels).astype(pixels.dtype),
                            1, window=window)
        factors, size = [], max(raster.width, raster.height)
        while size > 512:
            factors.append(2 ** (len(factors) + 1))
            size /= 2
    if factors and b:
        with rasterio.Env(TIFF_USE_OVR=True, COMPRESS_OVERVIEW="DEFLATE"), \
                rasterio.open(masked, "r+") as b:
            b.build_overviews(factors, Resampling.average)
        masked.with_name("masked.tif.ovr").rename(staged.with_name("staged.tif.ovr"))
    return staged


def drop_columns(path: Path, names: list[str]) -> None:
    """Rewrite the file without the named columns, as plain Parquet."""
    import pyarrow.parquet as pq

    table = pq.read_table(path)
    table = table.drop_columns([n for n in names if n in table.column_names])
    metadata = {k: v for k, v in (table.schema.metadata or {}).items() if k != b"geo"}
    pq.write_table(table.replace_schema_metadata(metadata), path, compression="zstd")


def extract(collection: str, out: Path, sources: dict | None = None,
            year: str | None = None) -> ExtractResult:
    """Extract, repair, sort and check one collection, writing ``out``.

    With ``year``, extract only that year of a yearly collection.
    """
    sources = sources or load_sources()
    entry = sources["collections"][collection]
    if year and entry.get("source") == "file":  # one file per year, so no count to compare
        out.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=f"extract-{collection}-") as tmp:
            if entry["kind"] == "raster":
                make_cog(entry["files"][year]["url"], Path(tmp), out, {**entry, **entry["files"][year]})
                return ExtractResult(0, 0, 0, multihash(out))
            if entry["kind"] == "layer":
                points, raw = Path(tmp) / "points.parquet", Path(tmp) / "raw.parquet"
                if not entry.get("point"):
                    repaired, nulls = download_year_shapes(entry, year, Path(tmp), raw)
                    for part in Path(tmp).iterdir():  # the sort needs the disk
                        if part.is_dir():
                            shutil.rmtree(part, ignore_errors=True)
                        elif part != raw:
                            part.unlink()
                    # Long lines fill a row group fast. Small groups let a reader fetch one area.
                    hilbert_sort(raw, out, "--write-memory", "4GB", "--row-group-size-mb", "64MB")
                    return ExtractResult(row_count(out), repaired, nulls, content_hash(out), 0)
                download_year(entry, year, Path(tmp), points)
                run([tool("gpio"), "add", "bbox", str(points), str(raw)])  # as every other layer has
                repaired, nulls, emptied = repair_geometries(raw, entry.get("envelope"))
                hilbert_sort(raw, out)
                return ExtractResult(row_count(out), repaired, nulls, content_hash(out), emptied)
            download_year(entry, year, Path(tmp), out)
        return ExtractResult(row_count(out), 0, 0, content_hash(out))
    url = layer_url(sources, collection)
    carto = entry.get("source") == "carto"
    where = nonempty(entry["table"]) if carto else None
    if year:
        where = " AND ".join(f"({w})" for w in (year_filter(entry["date_col"], year, entry.get("early_through")), where) if w)

    def count() -> int:
        if carto:
            return carto_count(entry["table"], where)
        if where:
            return int(get_json(f"{url}/query", {"where": where, "returnCountOnly": "true"})["count"])
        return probe(sources, collection).count

    before = count()
    out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix=f"extract-{collection}-") as tmp:
        workdir = Path(tmp)
        if entry["kind"] == "raster":
            make_cog(url, workdir, out, entry)
            repaired = nulls = emptied = 0
        elif entry.get("source") == "file" and entry["kind"] == "table":
            download_table(url, workdir, out, entry.get("sheet"))
            repaired = nulls = emptied = 0
        elif entry.get("source") == "file":
            raw = download_file(url, workdir, entry)
            repaired, nulls, emptied = repair_geometries(raw, entry.get("envelope"))
            hilbert_sort(raw, out)
        elif entry.get("source") == "carto":
            raw = workdir / "raw.parquet"
            # gpio reads a table without geometry as CSV and guesses each type
            # from the first rows. "geojson" makes it read GeoJSON, which keeps
            # text as text: board_decisions turns from digits to "ZP-2021-..."
            # after row 45,000.
            geojson = entry["kind"] == "layer" or entry.get("geojson")
            shape = "--geometry" if geojson else "--no-geometry"
            run([tool("gpio"), "extract", "carto", CARTO_SQL, entry["table"], str(raw),
                 shape, "--skip-hilbert", "--timeout", "1800",
                 *(["--where", where] if where else [])])
            if year:
                cast_columns(raw, carto_types(entry["table"]))
            if entry["kind"] == "layer":
                repaired, nulls, emptied = repair_geometries(raw, entry.get("envelope"))
                hilbert_sort(raw, out)
            else:
                if geojson:  # a table: drop the empty geometry and bbox gpio adds
                    drop_columns(raw, ["geometry", "bbox"])
                shutil.move(raw, out)
                repaired = nulls = emptied = 0
        elif entry["kind"] == "table":
            fetch_table(url, out, where or "1=1")
            repaired = nulls = emptied = 0
        else:
            raw = extract_layer(url, workdir)
            repaired, nulls, emptied = repair_geometries(raw, entry.get("envelope"))
            hilbert_sort(raw, out)

    if entry["kind"] == "raster":  # no rows to count. The checksum stands for the content.
        return ExtractResult(0, 0, 0, multihash(out))
    after = count()
    rows = row_count(out)
    # A file reports no row count before the download, so there is nothing to compare.
    if before is not None and not (before == after == rows):
        raise RuntimeError(
            f"{collection}: wrote {rows} rows, service reported {before} "
            f"before and {after} after; the source changed mid-extract"
        )
    return ExtractResult(rows, repaired, nulls, content_hash(out), emptied)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("collection")
    parser.add_argument("out", type=Path)
    parser.add_argument("--year", help="one year of a yearly collection")
    args = parser.parse_args()
    result = extract(args.collection, args.out, year=args.year)
    print(f"{args.collection}: {result.rows} rows, {result.repaired} repaired, "
          f"{result.null_geometries} null geometries, hash {result.content_hash}")
