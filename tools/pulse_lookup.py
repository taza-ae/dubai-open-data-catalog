#!/usr/bin/env python3
"""Look up old Dubai Pulse dataset links offline, one URL per line."""
import argparse
import csv
from pathlib import Path
import sys
from urllib.parse import urlsplit

TABLE = Path(__file__).resolve().parents[1] / "pulse-links.csv"
HOSTS = {"dubaipulse.gov.ae", "www.dubaipulse.gov.ae"}


def dataset_path(url):
    try:
        parts = urlsplit(url.strip())
    except ValueError:
        return None
    if parts.scheme not in ("http", "https") or parts.netloc.lower() not in HOSTS:
        return None
    path = parts.path.rstrip("/")
    return path if path.startswith("/data/") else None


def load_links():
    links = {}
    with TABLE.open(encoding="utf-8", newline="") as table:
        for row in csv.DictReader(table):
            key = dataset_path(row["old_url"])
            if not key or key in links:
                raise ValueError("Invalid or duplicate path in pulse-links.csv")
            links[key] = row
    return links


def report(lines, output):
    links = load_links()
    writer = csv.writer(output)
    writer.writerow(["line", "status", "old_key", "title", "new_url"])
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        key = dataset_path(line)
        row = links.get(key)
        if row is None:
            status = "unlisted path" if key else "unsupported URL"
            writer.writerow([number, status, "", "", ""])
        else:
            writer.writerow([number, row["status"], row["old_key"], row["title"], row["new_url"]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="*", help="Dataset page URLs. Omit to read from standard input.")
    args = parser.parse_args()
    report(args.url or sys.stdin, sys.stdout)


if __name__ == "__main__":
    main()
