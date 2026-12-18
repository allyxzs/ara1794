import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from glossario_esportivo.core import ACCENT, DEMO_TERMS, ENTRIES, chart_svg, lookup_one, parse_terms, search, summarize
from glossario_esportivo.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestGlossary(unittest.TestCase):
    def test_entries_trilingual(self):
        self.assertGreaterEqual(len(ENTRIES), 20)
        for en, pt, es, cat in ENTRIES:
            self.assertTrue(en and pt and es and cat)

    def test_lookup_each_language(self):
        self.assertEqual(lookup_one("offside")["pt"], "impedimento")
        self.assertEqual(lookup_one("impedimento")["es"], "fuera de juego")
        self.assertEqual(lookup_one("fuera de juego")["en"], "offside")

    def test_lookup_accents_and_case(self):
        self.assertTrue(lookup_one("PÊNALTI")["found"])
        self.assertTrue(lookup_one("  Apito ")["found"])

    def test_missing_term(self):
        self.assertFalse(lookup_one("unknown term")["found"])

    def test_search(self):
        self.assertTrue(any(r["en"] == "whistle" for r in search("apit")))

    def test_summarize_demo(self):
        s = summarize(DEMO_TERMS)
        self.assertEqual(s["count"], len(DEMO_TERMS))
        self.assertEqual(s["totals"]["found"], len(DEMO_TERMS) - 1)

    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            summarize([])
        with self.assertRaises(ValueError):
            parse_terms('{"terms": []}')

    def test_parse_example(self):
        with open(os.path.join(ROOT, "exemplo", "exemplo.json"), encoding="utf-8") as fh:
            self.assertEqual(len(parse_terms(fh.read())), 6)

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())
        self.assertIn(ACCENT, chart_svg())

    def test_page_trilingual(self):
        for lg in ('"en": {', '"pt": {', '"es": {'):
            self.assertIn(lg, PAGE)
        self.assertIn("localStorage", PAGE)
        self.assertIn("data-lang", PAGE)
        for key in ['sub', 'demo', 'run', 'input', 'results', 'score', 'average', 'best', 'items', 'empty', 'footer', 'hero', 'title', 'slogan']:
            self.assertGreaterEqual(PAGE.count('"' + key + '":'), 3, key)

    def test_readmes(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            en = fh.read()
        self.assertIn("README.pt-BR.md", en)
        self.assertIn("README.es.md", en)
        for name in ("README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                self.assertIn("README.md", fh.read())


if __name__ == "__main__":
    unittest.main()
