"""Sanity checks for the hand-edited data files in _data/.

These catch the most common editing mistakes (unquoted dates, missing keys,
typos in key names) before the site is built. Run with:
    python3 -m unittest discover -s tests
"""

import re
import unittest
from pathlib import Path

import yaml

DATA = Path(__file__).resolve().parent.parent / "_data"
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")


def load(name):
    with (DATA / name).open(encoding="utf-8") as f:
        return yaml.safe_load(f)


class DataFiles(unittest.TestCase):
    def check_items(self, items, required, allowed, filename):
        self.assertIsInstance(items, list, f"{filename} must be a list")
        for i, item in enumerate(items):
            where = f"{filename}, entry {i + 1} ({item})"
            self.assertIsInstance(item, dict, where)
            for key in required:
                self.assertIn(key, item, f"{where}: missing '{key}'")
            unknown = set(item) - set(allowed)
            self.assertFalse(unknown, f"{where}: unknown key(s) {unknown} (typo?)")
            if "date" in item:
                self.assertIsInstance(item["date"], str,
                                      f'{where}: write the date in quotes, e.g. date: "2026-05"')
                self.assertRegex(item["date"], DATE, f"{where}: date must be YYYY, YYYY-MM or YYYY-MM-DD")

    def test_talks(self):
        self.check_items(load("talks.yml"), ["date", "event"],
                         ["date", "event", "location", "host", "type", "title", "url", "slides"],
                         "talks.yml")

    def test_news(self):
        items = load("news.yml")
        self.check_items(items, ["date", "title"], ["date", "title", "text", "show_in_events"],
                         "news.yml")
        for item in items:
            self.assertRegex(item["date"], r"^\d{4}-\d{2}", f"news.yml: {item} needs a month")

    def test_highlights(self):
        years = load("highlights.yml")
        self.check_items(years, ["year", "items"], ["year", "items"], "highlights.yml")
        for entry in years:
            self.assertIsInstance(entry["year"], int, f"highlights.yml: year must be a number: {entry}")
            for item in entry["items"]:
                if item == "publications":
                    continue
                self.assertIsInstance(item, dict, f"highlights.yml {entry['year']}: {item!r}")
                self.assertIn("title", item)
                self.assertFalse(set(item) - {"title", "text"},
                                 f"highlights.yml {entry['year']}: unknown key in {item}")

    def test_publications_manual(self):
        manual = load("publications_manual.yml")
        self.assertIn("settings", manual)
        allowed = {"title", "doi", "badge", "links", "highlight", "highlight_label", "announce",
                   "news_preprint", "news_published", "citation", "url"}
        for arxiv_id, override in (manual.get("overrides") or {}).items():
            self.assertIsInstance(arxiv_id, str, f"quote the arXiv id {arxiv_id!r}")
            self.assertFalse(set(override) - allowed,
                             f"publications_manual.yml {arxiv_id}: unknown key(s)")
            for link in override.get("links", []):
                self.assertEqual(set(link), {"name", "url"}, f"{arxiv_id}: links need name and url")
        for arxiv_id in manual.get("exclude") or []:
            self.assertIsInstance(arxiv_id, str, f"quote the excluded arXiv id {arxiv_id!r}")
        for extra in manual.get("extra") or []:
            self.assertIn("title", extra)
            self.assertIsInstance(extra.get("date"), str, f"quote the date of {extra['title']}")


if __name__ == "__main__":
    unittest.main()
