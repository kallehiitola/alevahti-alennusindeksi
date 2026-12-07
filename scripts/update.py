#!/usr/bin/env python3
"""Bring new weekly editions of the Alevahti Alennusindeksi into this repository.

Alevahti freezes its discount index once per ISO week and serves each edition unchanged at
https://alevahti.com/alennusindeksi/<YYYY-MM-DD>. This script copies every edition that is not here yet
into data/viikot/ exactly as the site serves it, and rebuilds the combined table data/alennusindeksi.csv,
datapackage.json and the figures in README.md from the weekly files. Standard library only.

    python3 scripts/update.py            fetch new editions, then rebuild
    python3 scripts/update.py --offline  rebuild from the files already here
"""
import csv
import datetime
import io
import json
import os
import pathlib
import re
import sys
import time
import urllib.request
from zoneinfo import ZoneInfo

SITE = "https://alevahti.com"
INDEX = SITE + "/alennusindeksi"
AGENT = "alevahti-alennusindeksi-open-data/1.0 (+https://github.com/kallehiitola/alevahti-alennusindeksi)"
ROOT = pathlib.Path(__file__).resolve().parent.parent
WEEKS = ROOT / "data" / "viikot"
COMBINED = ROOT / "data" / "alennusindeksi.csv"
PACKAGE = ROOT / "datapackage.json"
README = ROOT / "README.md"
HELSINKI = ZoneInfo("Europe/Helsinki")

# The site's column names, in the site's order. A table with other columns stops the run: the meaning of the
# combined table depends on them.
SOURCE = ["kauppa", "yritysmyynti", "tuotteita", "alennettuja_tarjouksia", "30pv_alin_aineistossa",
          "30pv_alin_aineistossa_osuus_pct", "hinta_30pv_alimman_tasolla_tai_alle",
          "hinta_30pv_alimman_tasolla_osuus_pct", "mediaanialennus_pct", "hinnanlaskuja_7pv", "hinnanlaskuja_30pv",
          "hintatiedot_haettu", "tilanne"]
COLUMNS = ["edition_date", "iso_week", "row_type", "shop", "business_sales", "products", "discounted_products",
           "with_declared_30d_low", "with_declared_30d_low_pct", "at_or_below_declared_30d_low",
           "at_or_below_declared_30d_low_pct", "median_discount_pct", "observed_price_drops_7d",
           "observed_price_drops_30d", "prices_read_at", "snapshot_at"]
TOTAL = "Yhteensä (kuluttajatuotteet)"


def fetch(url):
    last = None
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": AGENT})
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read()
        except Exception as error:  # a short outage of the site must not lose a week
            last = error
            time.sleep(20 * (attempt + 1))
    raise SystemExit(f"Could not read {url}: {last}")


def published():
    """The edition days the site lists on the index page, oldest first."""
    days = sorted(set(re.findall(r'href="/alennusindeksi/(\d{4}-\d{2}-\d{2})"', fetch(INDEX).decode("utf-8"))))
    if not days:
        raise SystemExit("The index page lists no weekly editions; nothing was changed.")
    return days


def table(day, raw):
    """One weekly file as rows of the combined table. Raises when the file is not what the site publishes."""
    rows = list(csv.reader(io.StringIO(raw.decode("utf-8-sig")), delimiter=";"))
    if not rows or rows[0] != SOURCE:
        raise ValueError(f"{day}: unexpected columns {rows[0] if rows else None}")
    body = rows[1:]
    if len(body) < 2 or body[-1][0] != TOTAL:
        raise ValueError(f"{day}: the table does not end with the row '{TOTAL}'")
    snapshot = body[-1][12]
    taken = datetime.datetime.fromisoformat(snapshot.replace("Z", "+00:00")).astimezone(HELSINKI).date().isoformat()
    if taken != day:
        raise ValueError(f"{day}: the table was taken on {taken}")
    year, week, _ = datetime.date.fromisoformat(day).isocalendar()
    number = lambda v: v.replace(",", ".")
    out = []
    for r in body:
        if len(r) != len(SOURCE):
            raise ValueError(f"{day}: a row has {len(r)} fields")
        for count in (r[2], r[3], r[4], r[6], r[9], r[10]):
            if not count.isdigit():
                raise ValueError(f"{day}: not a count: {count!r}")
        if r[1] not in ("kyllä", "ei"):
            raise ValueError(f"{day}: unexpected value {r[1]!r} in yritysmyynti")
        out.append([day, f"{year}-W{week:02d}", "total" if r[0] == TOTAL else "shop", r[0],
                    "true" if r[1] == "kyllä" else "false", r[2], r[3], r[4], number(r[5]), r[6], number(r[7]),
                    number(r[8]), r[9], r[10], r[11], r[12]])
    return out


def finnish(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text


def english(value, digits=0):
    return f"{value:,.{digits}f}"


def between(text, name, block):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if start not in text or end not in text:
        raise SystemExit(f"README.md lacks the markers for {name}")
    return text[:text.index(start) + len(start)] + "\n" + block + "\n" + text[text.index(end):]


def rebuild():
    days = sorted(p.stem for p in WEEKS.glob("*.csv"))
    if not days:
        raise SystemExit("No weekly files in data/viikot")
    rows, editions = [], []
    for day in days:
        part = table(day, (WEEKS / f"{day}.csv").read_bytes())
        rows += part
        total = part[-1]
        editions.append({
            "day": day, "week": total[1],
            "shops": sum(1 for r in part if r[2] == "shop" and r[4] == "false" and int(r[6]) > 0),
            "discounted": int(total[6]), "with_low": int(total[7]),
            "with_low_pct": float(total[8]) if total[8] else None,
            "median": float(total[11]) if total[11] else None,
            "drops7": int(total[12]), "drops30": int(total[13]),
        })
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(COLUMNS)
    writer.writerows(rows)
    COMBINED.write_text(buffer.getvalue(), encoding="utf-8")

    package = json.loads(PACKAGE.read_text(encoding="utf-8"))
    package["version"] = editions[-1]["week"]
    package["temporal"] = {"start": days[0], "end": days[-1]}
    package["resources"] = [r for r in package["resources"] if not r["name"].startswith("viikko-")]
    for day in days:
        package["resources"].append({
            "name": f"viikko-{day}", "path": f"data/viikot/{day}.csv", "format": "csv", "mediatype": "text/csv",
            "encoding": "utf-8-sig", "dialect": {"delimiter": ";"},
            "title": f"Alennusindeksi {day}, as published at {INDEX}/{day}",
        })
    PACKAGE.write_text(json.dumps(package, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def day_fi(day):
        d = datetime.date.fromisoformat(day)
        return f"{d.day}.{d.month}.{d.year}"

    last = editions[-1]
    fi_latest = (f"Viimeisin julkaisu on päivältä {day_fi(last['day'])} (viikko {int(last['week'][-2:])}): "
                 f"{finnish(last['discounted'])} alennettua kuluttajatuotetta {last['shops']} kaupasta. Niistä "
                 f"{finnish(last['with_low'])} ({finnish(last['with_low_pct'], 1)} %) tiedoissa oli kaupan ilmoittama "
                 f"30 päivän alin hinta. Mediaanialennus oli {finnish(last['median'], 1)} %, ja Alevahti havaitsi "
                 f"{finnish(last['drops7'])} hinnanlaskua julkaisua edeltäneiden 7 päivän aikana.")
    en_latest = (f"The latest edition is of {last['day']} ({last['week']}): {english(last['discounted'])} discounted "
                 f"consumer products from {last['shops']} shops. For {english(last['with_low'])} of them "
                 f"({english(last['with_low_pct'], 1)}%) the shop's data included the declared lowest price of the "
                 f"previous 30 days. The median discount was {english(last['median'], 1)}%, and Alevahti observed "
                 f"{english(last['drops7'])} price drops in the 7 days before the edition.")
    fi_table = ["| Julkaisu | Viikko | Kauppoja, joilla alennuksia | Alennettuja tuotteita | 30 päivän alin hinta mukana | Mediaanialennus | Havaittuja hinnanlaskuja, 7 päivää |",
                "|---|---|---:|---:|---:|---:|---:|"]
    en_table = ["| Edition | Week | Shops with discounts | Discounted products | With declared 30-day low | Median discount | Observed price drops, 7 days |",
                "|---|---|---:|---:|---:|---:|---:|"]
    for e in reversed(editions):
        fi_table.append(f"| [{day_fi(e['day'])}]({INDEX}/{e['day']}) | {e['week']} | {e['shops']} | {finnish(e['discounted'])} | "
                        f"{finnish(e['with_low_pct'], 1)} % | {finnish(e['median'], 1)} % | {finnish(e['drops7'])} |")
        en_table.append(f"| [{e['day']}]({INDEX}/{e['day']}) | {e['week']} | {e['shops']} | {english(e['discounted'])} | "
                        f"{english(e['with_low_pct'], 1)}% | {english(e['median'], 1)}% | {english(e['drops7'])} |")
    text = README.read_text(encoding="utf-8")
    text = between(text, "viimeisin", fi_latest)
    text = between(text, "julkaisut", "\n".join(fi_table))
    text = between(text, "latest", en_latest)
    text = between(text, "editions", "\n".join(en_table))
    README.write_text(text, encoding="utf-8")
    return days


def main():
    offline = "--offline" in sys.argv
    WEEKS.mkdir(parents=True, exist_ok=True)
    new = []
    if not offline:
        have = {p.stem for p in WEEKS.glob("*.csv")}
        for day in published():
            if day in have:
                continue  # an edition is never rewritten on the site, so a stored week is never fetched again
            raw = fetch(f"{INDEX}/{day}.csv")
            table(day, raw)  # refuse a malformed table before it is stored
            (WEEKS / f"{day}.csv").write_bytes(raw)
            new.append(day)
            time.sleep(2)
    days = rebuild()
    print(f"EDITIONS {len(days)} latest {days[-1]} new {' '.join(new) or 'none'}")
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as handle:
            handle.write(f"new={' '.join(new)}\nlatest={days[-1]}\n")


if __name__ == "__main__":
    main()
