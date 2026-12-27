"""Run with python3 tools/test_pulse_lookup.py from the repository root."""
import csv
import io
import unittest

from pulse_lookup import TABLE, report


def run_lookup(lines):
    buffer = io.StringIO(newline="")
    report(lines, buffer)
    return list(csv.DictReader(io.StringIO(buffer.getvalue())))


class PulseLookupTests(unittest.TestCase):
    def test_every_record(self):
        with TABLE.open(encoding="utf-8", newline="") as table:
            source = list(csv.DictReader(table))
        rows = run_lookup(x["old_url"] for x in source)
        self.assertEqual(len(source), len(rows))
        for i, (actual, expected) in enumerate(zip(rows, source), 1):
            self.assertEqual(actual.pop("line"), str(i))
            self.assertEqual(actual, {k: expected[k] for k in actual})

    def test_paste_from_browser(self):
        url = "http://DubaiPulse.gov.ae/data/dld-registration/dld_rent_contracts-open/"
        rows = run_lookup(["", url + "?ref=guide#section", url])
        self.assertEqual([r["line"] for r in rows], ["2", "3"])
        self.assertEqual([r["new_url"] for r in rows], ["https://data.dubai/en/l/468586"] * 2)

    def test_no_guessing(self):
        lines = ["https://example.org/data/dld-registration/dld_rent_contracts-open",
                 "https://www.dubaipulse.gov.ae/data/unknown/dld_rent_contracts-open",
                 "https://www.dubaipulse.gov.ae/", "plain text"]
        rows = run_lookup(lines)
        self.assertEqual([r["status"] for r in rows],
                         ["unsupported URL", "unlisted path", "unsupported URL", "unsupported URL"])
        self.assertTrue(all(not r["new_url"] for r in rows))


if __name__ == "__main__":
    unittest.main()
