#!/usr/bin/env python3
"""Read the state of the city's ArcGIS services, and fetch the one table.

Every collection mirrors one layer of a FeatureServer (or a MapServer, with
"server": "MapServer"), listed in
``tools/sources.json``. Two numbers decide whether a refresh is needed:

- ``editingInfo.dataLastEditDate``: when the publisher last changed rows.
  Schema edits move ``lastEditDate`` but not this value, so a schema-only
  edit does not trigger a re-extract.
- ``returnCountOnly``: the row count the extract must reproduce.

An entry with ``"source": "carto"`` is a table on the City's Carto SQL API.
``carto_probe`` reads its row count and, when the entry names an
``edit_col``, the newest value in that column. Carto records no edit time of
its own. ``gpio extract carto`` extracts it (see ``extract.py``).

An entry with ``"source": "file"`` is one GeoJSON file at ``url``.
``file_probe`` reads its Last-Modified header and reports no row count.

A collection with ``kind: table`` has no geometry. ``portolan extract arcgis``
reports "0/0 layers" for a table (portolan-cli#812), so ``fetch_table`` pages
the query endpoint here instead.

Standard library only, apart from pyarrow in ``fetch_table``.
"""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, replace
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from stac_versions import NULL_YEAR
from pathlib import Path

SOURCES = Path(__file__).resolve().parent / "sources.json"

# ArcGIS Online throttles bursts. Three tries with a growing pause cover the
# transient 5xx and timeout responses seen from services.arcgis.com.
RETRIES = 3
TIMEOUT = 60
FETCH_THREADS = 4  # pages of a table fetched at once
CARTO_SQL = "https://phl.carto.com/api/v2/sql"


@dataclass(frozen=True)
class SourceState:
    """What the service reports right now for one collection."""

    collection: str
    layer_url: str
    data_last_edit: str
    count: int | None  # None for a file: its rows are known only after a download
    # For a yearly collection: {year: {"count": n, "edited": iso or None}}.
    years: dict | None = None


def load_sources(path: Path = SOURCES) -> dict:
    return json.loads(path.read_text())


def layer_url(sources: dict, collection: str) -> str:
    entry = sources["collections"][collection]
    if entry.get("source") == "file":
        return file_url(entry)
    if entry.get("source") == "carto":
        return f"{CARTO_SQL}?q=SELECT%20*%20FROM%20{entry['table']}"
    # An entry from another publisher, such as SEPTA, names its own org_url.
    org = entry.get("org_url", sources["org_url"])
    return f"{org}/{entry['service']}/{entry.get('server', 'FeatureServer')}/{entry.get('layer', 0)}"


def get_json(url: str, params: dict[str, str] | None = None) -> dict:
    """GET a JSON document, retrying transient failures.

    ArcGIS reports most errors with HTTP 200 and an ``error`` member, so that
    member is raised as an error too.
    """
    query = urllib.parse.urlencode({**(params or {}), "f": "json"})
    full = f"{url}?{query}"
    for attempt in range(1, RETRIES + 1):
        try:
            with urllib.request.urlopen(full, timeout=TIMEOUT) as response:
                body = json.load(response)
            if "error" in body:
                raise RuntimeError(f"{url}: {body['error']}")
            return body
        except (OSError, json.JSONDecodeError, RuntimeError):
            if attempt == RETRIES:
                raise
            time.sleep(5 * attempt)
    raise AssertionError("unreachable")


JKAN_RECORD = "https://raw.githubusercontent.com/opendataphilly/opendataphilly-jkan/main/_datasets/{}.md"


def file_url(entry: dict) -> str:
    """The current URL of a file entry.

    PASDA puts the release month in the file name, such as
    DOH_Hospitals202511.geojson. The jkan record links the newest release,
    so the newest link that matches ``jkan_match`` wins over ``url``.
    """
    pattern = entry.get("jkan_match")
    if not pattern:
        return entry["url"]
    slug = entry["frequency_source"].rstrip("/").rsplit("/", 1)[1]
    try:
        with urllib.request.urlopen(JKAN_RECORD.format(slug), timeout=TIMEOUT) as response:
            text = response.read().decode("utf-8", "replace")
    except OSError:
        return entry["url"]
    # The names differ only in the date, so the greatest string is the newest.
    return max(re.findall(pattern, text), default=entry["url"])


def file_probe(sources: dict, collection: str) -> SourceState:
    """The Last-Modified time of a file. A file reports no row count.

    A yearly file entry names one file per year in ``files``. Each year then
    has the edit time of its own file, or the newest of its ``parts`` or of its
    folder.
    """
    entry = sources["collections"][collection]
    if entry.get("mode") == "yearly":
        urls = {year: [p["url"] for p in f.get("parts") or [f]] for year, f in entry["files"].items()}
        edits = {url: last_modified(url) for url in {u for of_year in urls.values() for u in of_year}}
        years = {year: {"count": None, "edited": max(edits[u] for u in of_year)} for year, of_year in urls.items()}
        return SourceState(collection, urls[max(years)][0], max(edits.values()), None, years)
    url = file_url(entry)
    return SourceState(collection, url, last_modified(url), None)


def folder_files(url: str) -> dict[str, str]:
    """The ZIP files in an IIS folder listing, such as PASDA's: {url: edit time}.

    The listing gives each time in the server's own zone, which is Eastern time.
    """
    with urllib.request.urlopen(url, timeout=60) as response:
        page = response.read().decode("utf-8", "replace")
    rows = re.findall(r'(\d+/\d+/\d{4})\s+(\d+:\d\d [AP]M)\s+\d+ <a href="([^"]+\.zip)"', page, re.I)
    if not rows:
        raise RuntimeError(f"no ZIP files in the folder listing at {url}")
    zone = ZoneInfo("America/New_York")
    return {urllib.parse.urljoin(url, href): datetime.strptime(f"{day} {hour}", "%m/%d/%Y %I:%M %p")
            .replace(tzinfo=zone).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            for day, hour, href in rows}


def last_modified(url: str) -> str:
    """The Last-Modified time of ``url``, or the current time when it reports none."""
    if url.endswith("/"):  # a folder of files changes when one of its files does
        return max(folder_files(url).values())
    request = urllib.request.Request(url, method="HEAD")
    # Retry as get_json does: a host that sleeps when idle answers 502 while it wakes.
    for attempt in range(1, RETRIES + 1):
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                modified = response.headers.get("Last-Modified")
            break
        except OSError:
            if attempt == RETRIES:
                raise
            time.sleep(5 * attempt)
    return (datetime.strptime(modified, "%a, %d %b %Y %H:%M:%S GMT").strftime("%Y-%m-%dT%H:%M:%SZ")
            if modified else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


def iso_from_ms(ms: int) -> str:
    """An ArcGIS epoch-millisecond value as an ISO 8601 UTC string."""
    moment = datetime.fromtimestamp(ms / 1000, tz=timezone.utc)
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


# A date more than this far ahead is a typo, such as a debt dated 2029. Its
# row goes to the no-date year file, with the date unchanged.
FUTURE_DAYS = 31


def future_cutoff() -> str:
    """The first date that counts as the future, as YYYY-MM-DD in UTC."""
    # shortcut: the probe and the extract each compute it, so a run that
    # crosses midnight UTC can disagree by one day. The count check catches it.
    return (datetime.now(timezone.utc) + timedelta(days=FUTURE_DAYS)).strftime("%Y-%m-%d")


def carto_probe(sources: dict, collection: str) -> SourceState:
    """The row count of a Carto table, and the newest value of its edit_col.

    A table with no ``edit_col`` reports the current time as its edit time,
    so it is due every ``min_days``. The row hash then decides whether a new
    version is published.
    """
    entry = sources["collections"][collection]
    col = entry.get("edit_col")
    newest = f", max({col}) AS edited" if col else ""
    where = f" WHERE {nonempty(entry['table'])}"
    url = layer_url(sources, collection)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if entry.get("mode") == "yearly":
        body = get_json(CARTO_SQL, {"q": (
            f"SELECT CASE WHEN {entry['date_col']} >= '{future_cutoff()}' THEN NULL "
            f"ELSE extract(year FROM {entry['date_col']})::int END AS y, count(*) AS n"
            f"{newest} FROM {entry['table']}{where} GROUP BY 1")})
        years = {NULL_YEAR if r["y"] is None else str(r["y"]):
                 {"count": int(r["n"]), "edited": utc(r.get("edited"))} for r in body["rows"]}
        edits = [y["edited"] for y in years.values() if y["edited"]]
        return SourceState(collection, url, max(edits, default=now),
                           sum(y["count"] for y in years.values()), years)
    row = get_json(CARTO_SQL, {"q": f"SELECT count(*) AS n{newest} FROM {entry['table']}{where}"})["rows"][0]
    return SourceState(collection, url, utc(row.get("edited")) or now, int(row["n"]))


# Carto's row id and the source's object id fill even an empty row.
ROW_IDS = {"cartodb_id", "objectid", "the_geom_webmercator"}


def nonempty(table: str) -> str:
    """The SQL condition that keeps a row with at least one value.

    The City's tables hold a few rows with no value but their ids. The
    mirror leaves them out, and the probe and the extract use the same
    condition, so their counts agree.
    """
    names = get_json(CARTO_SQL, {"q": f"SELECT * FROM {table} LIMIT 0"})["fields"]
    return "NOT (" + " AND ".join(f"{n} IS NULL" for n in names if n not in ROW_IDS) + ")"


def utc(value: str | None) -> str | None:
    """A Carto timestamp as UTC ISO 8601, or None."""
    if not value:
        return None
    moment = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return moment.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fold_early(years: dict, through: int) -> dict:
    """Merge every year up to ``through`` into the year ``through``.

    A few rows before the source's real start are often wrong dates, such as
    one complaint in 2000. ``early_through`` in sources.json keeps them in
    one file, labelled with its last year, not in one file per year.
    """
    folded: dict = {}
    for year, row in years.items():
        key = str(through) if year != NULL_YEAR and int(year) <= through else year
        if key in folded:
            edits = [e for e in (folded[key]["edited"], row["edited"]) if e]
            folded[key] = {"count": folded[key]["count"] + row["count"],
                           "edited": max(edits, default=None)}
        else:
            folded[key] = dict(row)
    return folded


def probe(sources: dict, collection: str) -> SourceState:
    """The service's data edit time and row count for one collection."""
    through = sources["collections"][collection].get("early_through")
    if through:
        state = probe(dict(sources, collections={collection: {
            k: v for k, v in sources["collections"][collection].items() if k != "early_through"}}),
            collection)
        return replace(state, years=fold_early(state.years, through))
    if sources["collections"][collection].get("source") == "carto":
        return carto_probe(sources, collection)
    if sources["collections"][collection].get("source") == "file":
        return file_probe(sources, collection)
    url = layer_url(sources, collection)
    info = get_json(url)
    editing = info.get("editingInfo") or {}
    edited = editing.get("dataLastEditDate") or editing.get("lastEditDate")
    # A service without editingInfo reports the current time, as a Carto table
    # without edit_col does. It is then due every min_days, and the hash decides.
    edited = iso_from_ms(edited) if edited is not None else \
        datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    count = get_json(f"{url}/query", {"where": "1=1", "returnCountOnly": "true"})
    entry = sources["collections"][collection]
    years = arcgis_years(url, info, entry["date_col"], edited) \
        if entry.get("mode") == "yearly" else None
    return SourceState(collection, url, edited, int(count["count"]), years)


def arcgis_years(url: str, info: dict, date_col: str, edited: str) -> dict:
    """The row count of each year of ``date_col``, from one statistics query.

    ArcGIS reports one edit time for the whole service. The two newest years
    carry it, so a new edit reopens them. An older year has none and reopens
    only when its row count changes, as a Carto year without ``edit_col`` does.
    """
    oid = info.get("objectIdField") or next(
        f["name"] for f in info["fields"] if f["type"] == "esriFieldTypeOID")
    body = get_json(f"{url}/query", {
        "where": "1=1",
        "groupByFieldsForStatistics": date_col,
        "outStatistics": json.dumps([{"statisticType": "count", "onStatisticField": oid,
                                      "outStatisticFieldName": "n"}]),
    })
    # shortcut: one group per distinct date value, fine for a few hundred
    # dates. A timestamp column with a value per row needs a year expression.
    years: dict[str, int] = {}
    for feature in body["features"]:
        value, n = feature["attributes"][date_col], int(feature["attributes"]["n"])
        day = None if value is None else str(value)[:10] if isinstance(value, str) else iso_from_ms(value)[:10]
        year = NULL_YEAR if day is None or day >= future_cutoff() else day[:4]
        years[year] = years.get(year, 0) + n
    recent = sorted(y for y in years if y != NULL_YEAR)[-2:]
    return {y: {"count": n, "edited": edited if y in recent else None} for y, n in years.items()}


# Esri field types and the Arrow types the published table already uses.
# zoning_descriptions shipped objectid as int32, so OID maps to int32.
ESRI_TO_ARROW = {
    "esriFieldTypeOID": "int32",
    "esriFieldTypeInteger": "int32",
    "esriFieldTypeSmallInteger": "int16",
    "esriFieldTypeDouble": "float64",
    "esriFieldTypeSingle": "float32",
    "esriFieldTypeString": "string",
    "esriFieldTypeGUID": "string",
    "esriFieldTypeGlobalID": "string",
    "esriFieldTypeDate": "timestamp_ms",
    "esriFieldTypeBigInteger": "int64",
    "esriFieldTypeDateOnly": "date32",
}


def fetch_table(url: str, out: Path, where: str = "1=1") -> int:
    """Write every row of a non-spatial ArcGIS table that matches ``where`` to Parquet.

    Pages by objectid order with ``resultOffset``, FETCH_THREADS pages at a
    time. A page takes about 1.7 s on Election_Results, so one at a time
    made its 5.5 million rows take hours. Returns the row count written.
    The caller compares it with the count before and after.
    """
    from concurrent.futures import ThreadPoolExecutor

    import pyarrow as pa
    import pyarrow.parquet as pq

    info = get_json(url)
    page = int(info.get("maxRecordCount") or 1000)
    fields = info["fields"]
    oid = next(f["name"] for f in fields if f["type"] == "esriFieldTypeOID")
    total = int(get_json(f"{url}/query", {"where": where, "returnCountOnly": "true"})["count"])

    def fetch(offset: int) -> list[dict]:
        body = get_json(f"{url}/query", {
            "where": where,
            "outFields": "*",
            "orderByFields": oid,
            "resultOffset": str(offset),
            "resultRecordCount": str(page),
        })
        return [f["attributes"] for f in body.get("features", [])]

    with ThreadPoolExecutor(FETCH_THREADS) as pool:
        rows = [row for chunk in pool.map(fetch, range(0, total, page)) for row in chunk]

    columns = {}
    for field in fields:
        kind = ESRI_TO_ARROW.get(field["type"])
        if kind is None:
            raise RuntimeError(f"{url}: unmapped field type {field['type']}")
        values = [row.get(field["name"]) for row in rows]
        if kind == "timestamp_ms":
            columns[field["name"]] = pa.array(values, pa.timestamp("ms", "UTC"))
        elif kind == "date32":
            # The service returns a DateOnly value as an ISO "YYYY-MM-DD" string.
            columns[field["name"]] = pa.array(values, pa.string()).cast(pa.date32())
        else:
            columns[field["name"]] = pa.array(values, getattr(pa, kind)())
    out.parent.mkdir(parents=True, exist_ok=True)
    pq.write_table(pa.table(columns), out, compression="zstd")
    return len(rows)


if __name__ == "__main__":
    import sys

    data = load_sources()
    names = sys.argv[1:] or sorted(data["collections"])
    for name in names:
        state = probe(data, name)
        print(f"{name:24} {state.data_last_edit}  {state.count if state.count is not None else '?':>8} rows")
