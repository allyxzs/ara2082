import json
import os
import re
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from generation_ship.core import (DEMO, analyze, generations_aboard,
                                  genetic_risk, grafico_svg, notebook)
from generation_ship.server import make_server
from generation_ship.web import PAGINA

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_generations(self):
        self.assertEqual(generations_aboard(25), 1)
        self.assertEqual(generations_aboard(320), 13)
        self.assertEqual(generations_aboard(1400), 56)

    def test_genetic_risk(self):
        self.assertEqual(genetic_risk(5000), 0.0)
        self.assertAlmostEqual(genetic_risk(1000), 0.5)
        self.assertGreater(genetic_risk(90), 0.9)

    def test_notebook_math(self):
        r = notebook({"name": "x", "population": 1000, "voyage_years": 100,
                      "biome_area_m2": 100000, "recycling": 0.95, "decks": 5})
        self.assertEqual(r["food_area_needed_m2"], 55000)
        self.assertEqual(r["oxygen_area_m2"], 18000)
        self.assertEqual(r["water_loop_kg_day"], 12000)
        self.assertGreater(r["margin_pct"], 0)
        self.assertIn(r["verdict"], ("resilient", "fragile", "critical"))

    def test_validation(self):
        base = {"population": 100, "voyage_years": 100,
                "biome_area_m2": 10000, "recycling": 0.9, "decks": 2}
        for bad in ({"population": 0}, {"voyage_years": -5},
                    {"biome_area_m2": 0}, {"recycling": 1.5}, {"decks": 0}):
            with self.assertRaises(ValueError):
                notebook({**base, **bad})
        with self.assertRaises(ValueError):
            analyze([])

    def test_demo_ranked_and_grafico_deterministic(self):
        results = analyze(DEMO)
        self.assertEqual(len(results), 4)
        scores = [r["score"] for r in results]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("#38bdf8", grafico_svg())


class I18nTest(unittest.TestCase):
    def _keys(self, lang):
        start = PAGINA.index(f'"{lang}": {{')
        seg = PAGINA[start:PAGINA.index("}", start)]
        keys = set(re.findall(r'"([a-zA-Z0-9_]+)":', seg))
        keys.discard(lang)
        return keys

    def test_dictionaries_same_keys(self):
        en, pt, es = self._keys("en"), self._keys("pt"), self._keys("es")
        self.assertGreaterEqual(len(en), 20)
        self.assertEqual(en, pt)
        self.assertEqual(en, es)

    def test_selector_localstorage_english_default(self):
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "ara2082-lang", "localStorage", '||"en"'):
            self.assertIn(needle, PAGINA)

    def test_readmes_linked(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            for link in ("README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, text, f"{name} missing {link}")


class ApiTest(unittest.TestCase):
    def test_health_demo_notebook(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/api/health") as resp:
                health = json.load(resp)
            self.assertEqual(health["porta"], 20820)
            self.assertTrue(health["ok"])
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/api/demo") as resp:
                self.assertEqual(len(json.load(resp)["results"]), 4)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/notebook",
                data=json.dumps({"population": 2400, "voyage_years": 320,
                                 "biome_area_m2": 180000, "recycling": 0.96,
                                 "decks": 9}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as resp:
                body = json.load(resp)
            self.assertEqual(body["generations"], 13)
            bad = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/notebook",
                data=b'{"population": 0}',
                headers={"Content-Type": "application/json"})
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                urllib.request.urlopen(bad)
            self.assertEqual(ctx.exception.code, 400)
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
