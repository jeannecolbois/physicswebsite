"""Unit tests for scripts/update_publications.py (no network access needed).

Run with:  python3 -m unittest discover -s tests     (or: pytest)
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import update_publications as up  # noqa: E402

ARXIV_FEED = b"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom"
      xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/">
  <opensearch:totalResults>2</opensearch:totalResults>
  <entry>
    <id>http://arxiv.org/abs/2206.11788v3</id>
    <published>2022-06-23T15:00:00Z</published>
    <title>Partial lifting of degeneracy in the $J_1-J_2-J_3$ Ising
      antiferromagnet on the kagome lattice</title>
    <author><name>Jeanne Colbois</name></author>
    <author><name>Bram Vanhecke</name></author>
    <arxiv:doi>10.1103/PhysRevB.106.174403</arxiv:doi>
    <arxiv:journal_ref>Phys. Rev. B 106, 174403 (2022)</arxiv:journal_ref>
  </entry>
  <entry>
    <id>http://arxiv.org/abs/2512.09029v1</id>
    <published>2025-12-09T10:00:00Z</published>
    <title>Extreme statistics</title>
    <author><name>Bruno Colbois</name></author>
  </entry>
</feed>
"""

CROSSREF_MESSAGE = {
    "DOI": "10.1103/h9mp-t4qz",
    "type": "journal-article",
    "container-title": ["Physical Review Letters"],
    "short-container-title": ["Phys. Rev. Lett."],
    "volume": "136",
    "article-number": "197101",
    "published": {"date-parts": [[2026, 5, 15]]},
    "author": [{"given": "Ashirbad", "family": "Padhan"},
               {"given": "Jeanne", "family": "Colbois"}],
}

MANUAL = {
    "settings": {"author_names": ["Jeanne Colbois", "J. Colbois"], "me": "J. Colbois"},
    "exclude": ["0000.00000"],
    "overrides": {"2510.24704": {"links": [{"name": "Visual abstract", "url": "https://x"}]}},
    "extra": [{"title": "PhD Thesis", "kind": "thesis", "date": "2022",
               "authors": ["J. Colbois"]}],
}


def record(arxiv_id, submitted, authors, journal=None, journal_ref=""):
    return {"arxiv": {"arxiv_id": arxiv_id, "version": "v1", "submitted": submitted,
                      "title": f"Paper {arxiv_id}", "authors": authors,
                      "journal_ref": journal_ref, "doi": ""},
            "journal": journal}


def journal(doi, published, name="Physical Review B", short="Phys. Rev. B"):
    return {"doi": doi, "journal": name, "journal_short": short, "volume": "1",
            "number": "2", "published": published, "authors": []}


class TextHelpers(unittest.TestCase):
    def test_initials(self):
        self.assertEqual(up.initials("Jeanne"), "J.")
        self.assertEqual(up.initials("Jean-Baptiste"), "J.-B.")
        self.assertEqual(up.initials("L. J."), "L. J.")
        self.assertEqual(up.initials("Laura J."), "L. J.")

    def test_split_name_keeps_particles(self):
        self.assertEqual(up.split_name("Karyn Le Hur"), ("Karyn", "Le Hur"))
        self.assertEqual(up.split_name("Jeanne Colbois"), ("Jeanne", "Colbois"))
        self.assertEqual(up.split_name("Plato"), ("", "Plato"))

    def test_same_person_ignores_accents_and_punctuation(self):
        self.assertTrue(up.same_person("J. Colbois", ["J Colbois"]))
        self.assertTrue(up.same_person("Gabriel Lemarié", ["Gabriel Lemarie"]))
        self.assertFalse(up.same_person("Bruno Colbois", ["Jeanne Colbois", "J. Colbois"]))

    def test_latex_to_html(self):
        self.assertEqual(up.latex_to_html("the $J_1-J_2-J_3$ model"),
                         "the J<sub>1</sub>-J<sub>2</sub>-J<sub>3</sub> model")
        self.assertEqual(up.latex_to_html("a $C_{3}$-symmetric $\\alpha$ & b"),
                         "a C<sub>3</sub>-symmetric α &amp; b")

    def test_titles_match(self):
        self.assertTrue(up.titles_match(
            "Extreme statistics as a probe of the superfluid to Bose-glass "
            "Berezinskii–Kosterlitz–Thouless transition",
            "Extreme statistics as a probe of the superfluid to Bose-glass "
            "Berezinskii-Kosterlitz-Thouless transition"))
        self.assertFalse(up.titles_match("Breaking the chains", "Solving frustrated Ising models"))

    def test_join_names(self):
        self.assertEqual(up.join_names(["A"]), "A")
        self.assertEqual(up.join_names(["A", "B", "C"]), "A, B and C")


class Parsers(unittest.TestCase):
    def test_parse_arxiv_feed(self):
        entries = up.parse_arxiv_feed(ARXIV_FEED)
        self.assertEqual(len(entries), 2)
        first = entries[0]
        self.assertEqual(first.arxiv_id, "2206.11788")
        self.assertEqual(first.version, "v3")
        self.assertEqual(first.submitted, "2022-06-23")
        self.assertEqual(first.doi, "10.1103/PhysRevB.106.174403")
        self.assertNotIn("\n", first.title)
        self.assertEqual(first.authors, ["Jeanne Colbois", "Bram Vanhecke"])

    def test_parse_crossref_work(self):
        info = up.parse_crossref_work(CROSSREF_MESSAGE)
        self.assertEqual(info.journal_short, "Phys. Rev. Lett.")
        self.assertEqual(info.published, "2026-05-15")
        self.assertEqual(up.citation(info.__dict__), "Phys. Rev. Lett. 136, 197101 (2026)")
        self.assertEqual(up.journal_label(info.journal, info.journal_short), "PRL")

    def test_crossref_partial_date_and_page(self):
        message = dict(CROSSREF_MESSAGE, published={"date-parts": [[2021, 4]]},
                       page="115365-115380")
        del message["article-number"]
        info = up.parse_crossref_work(message)
        self.assertEqual(info.published, "2021-04-01")
        self.assertEqual(info.number, "115365")


class BuildPublications(unittest.TestCase):
    def setUp(self):
        self.cache = {
            "2004.13526": record("2004.13526", "2020-04-28", ["Oleg Sotnikov", "J. Colbois"],
                                 journal("10.1000/a", "2021-02-10")),
            "2006.14341": record("2006.14341", "2020-06-25", ["Bram Vanhecke", "Jeanne Colbois"],
                                 journal("10.1000/b", "2021-01-14")),
            "2510.24704": record("2510.24704", "2025-10-28", ["Ashirbad Padhan", "Jeanne Colbois"],
                                 journal("10.1000/c", "2026-05-15", "Physical Review Letters",
                                         "Phys. Rev. Lett.")),
            "2512.09029": record("2512.09029", "2025-12-09", ["Jeanne Colbois", "Natalia Chepiga"]),
            "0000.00000": record("0000.00000", "2025-01-01", ["Jeanne Colbois"]),
        }
        self.pubs = up.build_publications(self.cache, MANUAL)
        self.by_id = {p["id"]: p for p in self.pubs}

    def test_excluded_papers_are_dropped(self):
        self.assertNotIn("0000.00000", self.by_id)

    def test_articles_numbered_by_arxiv_submission(self):
        self.assertEqual(self.by_id["2004.13526"]["number"], 1)
        self.assertEqual(self.by_id["2006.14341"]["number"], 2)
        self.assertEqual(self.by_id["2510.24704"]["number"], 3)
        self.assertNotIn("number", self.by_id["2512.09029"])

    def test_order_within_year_follows_numbers(self):
        ids = [p["id"] for p in self.pubs if p["year"] == 2021]
        self.assertEqual(ids, ["2006.14341", "2004.13526"])

    def test_preprint_year_is_submission_year(self):
        self.assertEqual(self.by_id["2512.09029"]["kind"], "preprint")
        self.assertEqual(self.by_id["2512.09029"]["year"], 2025)
        self.assertEqual(self.by_id["2510.24704"]["year"], 2026)

    def test_my_name_is_normalized(self):
        self.assertIn("J. Colbois", self.by_id["2006.14341"]["authors"])
        self.assertEqual(self.by_id["2006.14341"]["coauthors"], ["Bram Vanhecke"])

    def test_overrides_and_extras(self):
        self.assertEqual(self.by_id["2510.24704"]["links"][0]["name"], "Visual abstract")
        thesis = [p for p in self.pubs if p["kind"] == "thesis"][0]
        self.assertEqual(thesis["year"], 2022)
        self.assertFalse(thesis["highlight"])

    def test_highlight_labels(self):
        self.assertTrue(self.by_id["2510.24704"]["highlight"])
        self.assertEqual(self.by_id["2510.24704"]["highlight_label"], "PRL")
        self.assertFalse(self.by_id["2512.09029"]["highlight"])

    def test_editors_suggestion_detected_from_journal_ref(self):
        cache = {"2504.00001": record("2504.00001", "2025-04-14", ["Jeanne Colbois"],
                                      journal("10.1000/d", "2025-12-15"),
                                      journal_ref="Phys. Rev. B 112, 224207 (2025). Editors' Suggestion")}
        pub = up.build_publications(cache, MANUAL)[0]
        self.assertEqual(pub["badge"], "Editor's suggestion")
        self.assertEqual(pub["highlight_label"], "PRB Editor's suggestion")


class BuildNews(unittest.TestCase):
    def test_preprint_and_publication_news(self):
        cache = {
            "2510.24704": record("2510.24704", "2025-10-28", ["Ashirbad Padhan", "Jeanne Colbois"],
                                 journal("10.1000/c", "2026-05-15", "Physical Review Letters",
                                         "Phys. Rev. Lett.")),
            "2512.09029": record("2512.09029", "2025-12-09", ["Jeanne Colbois", "Natalia Chepiga"]),
        }
        news = up.build_news(up.build_publications(cache, MANUAL))
        self.assertEqual([(n["date"], n["title"]) for n in news],
                         [("2026-05", "PRL"), ("2025-12", "New preprint"),
                          ("2025-10", "New preprint")])
        self.assertIn("with Natalia Chepiga", news[1]["text"])
        self.assertIn("[Physical Review Letters](https://doi.org/10.1000/c)", news[0]["text"])

    def test_no_preprint_news_when_published_before_arxiv(self):
        cache = {"2504.00001": record("2504.00001", "2026-09-07", ["Jeanne Colbois"],
                             journal("10.1000/e", "2026-08-27", "Nature Communications", "Nat Commun"))}
        news = up.build_news(up.build_publications(cache, MANUAL))
        self.assertEqual([n["title"] for n in news], ["Nat. Commun."])

    def test_announce_false_and_custom_text(self):
        manual = dict(MANUAL, overrides={"2504.00001": {"announce": False},
                                         "2602.00002": {"news_preprint": "Custom!"}})
        cache = {"2504.00001": record("2504.00001", "2026-01-01", ["Jeanne Colbois"]),
                 "2602.00002": record("2602.00002", "2026-02-01", ["Jeanne Colbois"])}
        news = up.build_news(up.build_publications(cache, manual))
        self.assertEqual([n["text"] for n in news], ["Custom!"])


class ImportedTextIsSafe(unittest.TestCase):
    """Text from arXiv/Crossref is typed by other people: it must not become HTML or links."""

    ATTACKS = ['<script>alert(1)</script>', '<img src=x onerror=alert(1)>',
               '[click](javascript:alert(1))', '*x*{: onmouseover="alert(1)"}', '`code`']

    def assert_inert(self, text):
        for bad in ("<script", "<img", "](javascript", "{:", "`"):
            self.assertNotIn(bad, text)

    def test_safe_text(self):
        for attack in self.ATTACKS:
            self.assert_inert(up.safe_text(attack))
        self.assertEqual(up.safe_text("Tom & Jerry"), "Tom &amp; Jerry")

    def test_title_with_markdown_or_html(self):
        for attack in self.ATTACKS:
            self.assert_inert(up.latex_to_html(attack + " and $J_1 [x](javascript:y)$"))

    def test_every_imported_field_is_escaped(self):
        evil = self.ATTACKS[1] + " " + self.ATTACKS[2] + " " + self.ATTACKS[3]
        cache = {
            "2601.00001": record("2601.00001", "2026-01-05", ["Jeanne Colbois", evil],
                                 journal_ref=evil),
            "2602.00002": record("2602.00002", "2026-02-05", ["Jeanne Colbois", evil],
                                 journal("10.1000/x", "2026-03-01", evil, evil)),
        }
        cache["2601.00001"]["arxiv"]["title"] = evil
        cache["2602.00002"]["journal"]["authors"] = [["Jeanne", "Colbois"], [evil, evil]]
        pubs = up.build_publications(cache, MANUAL)
        news = up.build_news(pubs)
        self.assertEqual(len(pubs), 3)  # 2 papers + the thesis from MANUAL
        for pub in pubs:
            for key in ("title", "citation", "journal", "journal_label", "highlight_label"):
                self.assert_inert(str(pub.get(key, "")))
            for name in pub.get("authors", []) + pub.get("coauthors", []):
                self.assert_inert(name)
        for item in news:
            self.assert_inert(item["text"])

    def test_bad_doi_gives_no_link(self):
        cache = {"2603.00003": record("2603.00003", "2026-03-05", ["Jeanne Colbois"],
                                      journal('10.1000/x"><script>alert(1)', "2026-04-01"))}
        cache_bad = {"2603.00003": record("2603.00003", "2026-03-05", ["Jeanne Colbois"],
                                          journal("javascript:alert(1)", "2026-04-01"))}
        pub = up.build_publications(cache, MANUAL)[0]
        for char in '"<>()':                    # percent-encoded in the link
            self.assertNotIn(char, pub["url"])
        self.assertTrue(pub["url"].startswith("https://doi.org/10.1000/x"))
        pub = up.build_publications(cache_bad, MANUAL)[0]
        self.assertNotIn("url", pub)
        self.assertNotIn("doi", pub)

    def test_bad_arxiv_id_is_skipped(self):
        cache = {'2604.00004"><script>': record('2604.00004"><script>', "2026-04-05",
                                                ["Jeanne Colbois"]),
                 "cond-mat/0601001": record("cond-mat/0601001", "2006-01-01",
                                            ["Jeanne Colbois"])}
        ids = [p["id"] for p in up.build_publications(cache, MANUAL)]
        self.assertEqual(sorted(ids), ["cond-mat/0601001", "phd-thesis"])


if __name__ == "__main__":
    unittest.main()
