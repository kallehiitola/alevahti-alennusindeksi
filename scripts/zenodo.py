#!/usr/bin/env python3
"""Publish the files of this repository as a version of the dataset's Zenodo record.

    ZENODO_TOKEN=... python3 scripts/zenodo.py first <draft id>   fill an empty draft and publish it (done once)
    ZENODO_TOKEN=... python3 scripts/zenodo.py new-version        publish the current files as the next version
    add --dry-run to do everything except publishing; a draft made by new-version is then discarded

zenodo.json keeps the record's numbers between runs. A published version cannot be changed or removed, so the
script publishes only after Zenodo has returned the metadata and the file list it was given. Standard library only.
"""
import csv
import hashlib
import io
import json
import os
import pathlib
import sys
import urllib.error
import urllib.request
import zipfile

API = "https://zenodo.org/api"
ROOT = pathlib.Path(__file__).resolve().parent.parent
STATE = ROOT / "zenodo.json"
COMBINED = ROOT / "data" / "alennusindeksi.csv"
REPOSITORY = "https://github.com/kallehiitola/alevahti-alennusindeksi"
INDEX = "https://alevahti.com/alennusindeksi"
METHOD = "https://alevahti.com/oppaat/nain-alevahti-vertailee"


def call(method, url, body=None, raw=None, expect=(200, 201, 202, 204)):
    headers = {"Authorization": "Bearer " + os.environ["ZENODO_TOKEN"]}
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if raw is not None:
        data = raw
        headers["Content-Type"] = "application/octet-stream"
    request = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            text = response.read().decode("utf-8")
            status = response.status
    except urllib.error.HTTPError as error:
        raise SystemExit(f"Zenodo answered {error.code} to {method} {url.split('?')[0]}: {error.read().decode('utf-8', 'replace')[:600]}")
    if status not in expect:
        raise SystemExit(f"Zenodo answered {status} to {method} {url}")
    return json.loads(text) if text.strip() else None


def editions():
    rows = list(csv.DictReader(io.StringIO(COMBINED.read_text(encoding="utf-8"))))
    totals = [r for r in rows if r["row_type"] == "total"]
    shops = lambda day: sum(1 for r in rows if r["edition_date"] == day and r["row_type"] == "shop"
                            and r["business_sales"] == "false" and int(r["discounted_products"]) > 0)
    return totals, shops


def metadata():
    totals, shops = editions()
    first, last = totals[0], totals[-1]
    number = lambda v: f"{int(v):,}"
    description = (
        "<p>Weekly per-shop statistics on discounted products in online shops that sell to Finland, published by "
        f"Alevahti (<a href=\"https://alevahti.com\">alevahti.com</a>), a free Finnish price watch and deal comparison "
        "service run by Ludoitte Oy. Once a week the Alennusindeksi (\"discount index\") records for each shop the "
        "number of discounted products, the number for which the shop states the lowest price of the previous 30 days "
        "(Finnish Consumer Protection Act, chapter 2, section 11, which implements the price reduction rule of the EU "
        "Omnibus Directive), the median discount, and the number of products whose price Alevahti itself observed "
        "falling.</p>"
        f"<p>This version holds {len(totals)} weekly editions, from {first['edition_date']} to {last['edition_date']}. "
        f"The latest edition ({last['iso_week']}) covers {number(last['discounted_products'])} discounted consumer "
        f"products from {shops(last['edition_date'])} shops; for {last['with_declared_30d_low_pct']}% of them the "
        f"shop's data included the declared 30-day low, and the median discount was {last['median_discount_pct']}%.</p>"
        "<p><strong>Files.</strong> <code>alennusindeksi.csv</code> has every week in one table (comma-separated, "
        "decimal point, UTF-8, English column names). The zip file has the same table, each week's table exactly as "
        f"published at <a href=\"{INDEX}\">{INDEX}</a> (semicolon-separated, decimal comma, Finnish column names), a "
        "README in Finnish and English that describes every column, and a Frictionless <code>datapackage.json</code>."
        "</p>"
        "<p><strong>Reading the figures.</strong> A missing 30-day low in the data does not mean that a shop breaks "
        "the law: the shop may show the price on its own product page in a form Alevahti does not read. The data is "
        "neither the whole market nor the shops' whole range, the number of shops followed has grown from 8 to about "
        "80 during November 2026, and the index does not rank shops. Price drops are Alevahti's own observations, not "
        "statements by the shops. Since 5 December 2026 a return to a price the product already had within the "
        "previous 30 days is not counted as a drop; editions up to 30 November 2026 were stored before that change.</p>"
        f"<p>A published week is never changed. New weeks are added as new versions. Current figures and the method "
        f"in Finnish: <a href=\"{INDEX}\">{INDEX}</a>.</p>"
    )
    return {
        "upload_type": "dataset",
        "title": "Alevahti Alennusindeksi: weekly discount statistics from Finnish online shops",
        "creators": [{"name": "Alevahti (Ludoitte Oy)"}],
        "description": description,
        "access_right": "open",
        "license": "cc-by-4.0",
        "language": "fin",
        "publication_date": last["edition_date"],
        "version": last["iso_week"],
        "keywords": ["Finland", "e-commerce", "online shops", "discounts", "price monitoring", "30-day lowest price",
                     "Omnibus Directive", "consumer protection", "alennus", "hintaseuranta", "verkkokauppa",
                     "Alevahti"],
        "related_identifiers": [
            {"identifier": INDEX, "relation": "isDerivedFrom", "resource_type": "dataset"},
            {"identifier": METHOD, "relation": "isDocumentedBy", "resource_type": "publication-other"},
            {"identifier": REPOSITORY, "relation": "isSupplementedBy", "resource_type": "software"},
        ],
    }, last


def archive(week):
    """The repository's data and its description as one zip, the same bytes on every run for the same files."""
    names = ["README.md", "LICENSE", "CITATION.cff", "datapackage.json", "data/alennusindeksi.csv"]
    names += sorted("data/viikot/" + p.name for p in (ROOT / "data" / "viikot").glob("*.csv"))
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as bundle:
        for name in names:
            info = zipfile.ZipInfo("alevahti-alennusindeksi/" + name, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            bundle.writestr(info, (ROOT / name).read_bytes())
    return f"alevahti-alennusindeksi-{week}.zip", buffer.getvalue()


def fill(draft, dry):
    """Give the draft this repository's files and metadata, read both back, and publish unless dry."""
    meta, last = metadata()
    files = {"alennusindeksi.csv": COMBINED.read_bytes()}
    name, blob = archive(last["iso_week"])
    files[name] = blob
    for old in call("GET", f"{API}/deposit/depositions/{draft['id']}/files") or []:
        call("DELETE", f"{API}/deposit/depositions/{draft['id']}/files/{old['id']}")
    for key, blob in files.items():
        call("PUT", f"{draft['links']['bucket']}/{key}", raw=blob)
    call("PUT", f"{API}/deposit/depositions/{draft['id']}", body={"metadata": meta})
    back = call("GET", f"{API}/deposit/depositions/{draft['id']}")
    stored = {f["filename"]: f["checksum"] for f in back["files"]}
    expected = {key: hashlib.md5(blob).hexdigest() for key, blob in files.items()}
    if stored != expected:
        raise SystemExit(f"Zenodo holds other files than were sent: {sorted(stored)} against {sorted(expected)}")
    for field in ("title", "version", "publication_date", "license", "access_right"):
        if back["metadata"].get(field) != meta[field]:
            raise SystemExit(f"Zenodo stored {field} as {back['metadata'].get(field)!r}, not {meta[field]!r}")
    print(f"DRAFT {draft['id']} version {meta['version']} date {meta['publication_date']} files {sorted(stored)}")
    if dry:
        return None
    done = call("POST", f"{API}/deposit/depositions/{draft['id']}/actions/publish")
    state = {"concept_doi": done["conceptdoi"], "latest_deposition": done["id"], "latest_doi": done["doi"],
             "latest_edition": last["edition_date"], "latest_version": meta["version"]}
    STATE.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    print(f"PUBLISHED {done['doi']} (all versions {done['conceptdoi']})")
    return done


def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry = "--dry-run" in sys.argv
    if not os.environ.get("ZENODO_TOKEN"):
        raise SystemExit("ZENODO_TOKEN is not set")
    if args[:1] == ["first"] and len(args) == 2:
        fill(call("GET", f"{API}/deposit/depositions/{int(args[1])}"), dry)
    elif args == ["new-version"]:
        state = json.loads(STATE.read_text(encoding="utf-8"))
        _, last = metadata()
        if not dry and state["latest_edition"] >= last["edition_date"]:
            print(f"UP_TO_DATE {state['latest_doi']} holds edition {state['latest_edition']}")
            return
        opened = call("POST", f"{API}/deposit/depositions/{state['latest_deposition']}/actions/newversion")
        draft = call("GET", opened["links"]["latest_draft"])
        try:
            fill(draft, dry)
        finally:
            if dry:
                call("POST", f"{API}/deposit/depositions/{draft['id']}/actions/discard", expect=(200, 201, 204))
                print(f"DISCARDED draft {draft['id']}")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
