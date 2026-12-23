#!/usr/bin/env python3
"""Checks that the files of the catalogue agree with each other. Standard library only, no network:
python3 tools/check.py

- catalog.csv and catalog.json hold the same entries, each with its own portal id and key;
- the number of columns an entry states is the number of rows it has in columns.csv;
- every entry has its page under datasets/, and no page is left without an entry;
- pulse-links.csv: every old address that has a new home points to an entry of the catalogue.
"""
import collections
import csv
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATUS = {"same key", "renamed", "not found on the new portal"}
errors = []


def table(name):
    with open(os.path.join(ROOT, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


catalog = table("catalog.csv")
columns = table("columns.csv")
links = table("pulse-links.csv")
with open(os.path.join(ROOT, "catalog.json"), encoding="utf-8") as f:
    as_json = json.load(f)

ids = [r["portal_id"] for r in catalog]
for field in ("portal_id", "key", "page"):
    values = [r[field] for r in catalog]
    for value, n in collections.Counter(values).items():
        if n > 1 or not value:
            errors.append("catalog.csv: %s %r is there %d times" % (field, value, n))

if as_json["count"] != len(catalog) or len(as_json["datasets"]) != len(catalog):
    errors.append("catalog.json holds %d entries, catalog.csv %d" % (len(as_json["datasets"]), len(catalog)))
else:
    for row, item in zip(catalog, as_json["datasets"]):
        if {k: str(v if v is not None else "") for k, v in item.items()} != row:
            errors.append("catalog.json and catalog.csv differ at %s" % row["key"])
            break

per_entry = collections.Counter(r["portal_id"] for r in columns)
for r in catalog:
    if int(r["columns"] or 0) != per_entry.get(r["portal_id"], 0):
        errors.append("%s: states %s columns, columns.csv has %d" % (r["key"], r["columns"] or 0, per_entry.get(r["portal_id"], 0)))
    if r["kind"] not in ("dataset", "statistics table"):
        errors.append("%s: unknown kind %r" % (r["key"], r["kind"]))
    if r["portal_url"] != "https://data.dubai/en/l/" + r["portal_id"]:
        errors.append("%s: portal_url does not match its portal id" % r["key"])
    if r["page"] != "datasets/%s/%s.md" % (r["entity_code"], r["dataset"]):
        errors.append("%s: page is not datasets/<entity>/<dataset>.md" % r["key"])
    elif not os.path.isfile(os.path.join(ROOT, r["page"])):
        errors.append("%s: page %s is missing" % (r["key"], r["page"]))

pages = {os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, "/")
         for d, _, fs in os.walk(os.path.join(ROOT, "datasets")) for f in fs if f.endswith(".md")}
for extra in sorted(pages - {r["page"] for r in catalog} - {"datasets/README.md"}):
    errors.append("%s has no entry in catalog.csv" % extra)

for r in links:
    if r["status"] not in STATUS:
        errors.append("pulse-links.csv: unknown status %r" % r["status"])
    elif r["status"] == "not found on the new portal":
        if r["portal_id"] or r["new_url"]:
            errors.append("pulse-links.csv: %s is not found yet has a new address" % r["old_key"])
    elif r["portal_id"] not in ids or r["new_url"] != "https://data.dubai/en/l/" + r["portal_id"]:
        errors.append("pulse-links.csv: %s points outside the catalogue" % r["old_key"])

for e in errors[:40]:
    print("FAIL  " + e)
print("%d entries, %d columns, %d old addresses, %d pages: %s" % (
    len(catalog), len(columns), len(links), len(pages), "%d problems" % len(errors) if errors else "all checks passed"))
sys.exit(1 if errors else 0)
