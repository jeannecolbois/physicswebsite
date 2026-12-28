"""Tests for the pull request description (scripts/describe_changes.py)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from describe_changes import describe  # noqa: E402


def paper(pid="2601.00001", **kw):
    return {"id": pid, "title": "A title", "kind": "preprint", "authors": ["J. Colbois"],
            "arxiv_url": f"https://arxiv.org/abs/{pid}", "year": 2026, **kw}


class Describe(unittest.TestCase):
    def test_no_change(self):
        self.assertIsNone(describe([paper()], [paper()], [], []))

    def test_new_paper_and_news(self):
        news = [{"date": "2026-01", "title": "New preprint", "text": "hello", "source": "2601.00001"}]
        title, body = describe([], [paper()], [], news)
        self.assertEqual(title, "New paper: A title")
        self.assertIn("https://arxiv.org/abs/2601.00001", body)
        self.assertIn("hello", body)

    def test_published(self):
        new = paper(kind="article", highlight=True, citation="PRL 1, 2 (2026)", number=1)
        title, body = describe([paper()], [new], [], [])
        self.assertEqual(title, "Now published: A title")
        self.assertIn("Highlights 2026", body)

    def test_removed_and_updated(self):
        title, body = describe([paper(), paper("2601.00002")], [paper(title="B")], [], [])
        self.assertIn("(+1 more)", title)
        self.assertIn("**Removed:**", body)
        self.assertIn("**Updated details** (title)", body)

    def test_mentions_are_inert(self):
        title, body = describe([], [paper(title="Hi @someone")], [], [])
        self.assertNotIn("@someone", title + body)


if __name__ == "__main__":
    unittest.main()
