import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from stage_gallery_v1 import LANGS, stage, assignment
from check_gallery_v1 import check
from build_preview_pages import stage_pages_gallery


class GalleryStageTest(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.site = Path(self.tmp.name).resolve()
        for file in ("index.html", "gallery.js", "gallery-locales.js", "a4-analytics.js"):
            self.write(file, (ROOT / "docs" / file).read_text(encoding="utf-8"))
        # This legacy fixture deliberately exercises the original seven-locale
        # staging route, independent of the repository's configured pilot inputs.
        ui = assignment(self.site / "gallery-locales.js", "A4_LOCALES")
        ui["chrome"] = {name: ui["chrome"][name] for name in LANGS}
        self.write("gallery-locales.js", "window.A4_LOCALES=" + json.dumps(ui) + ";")
        self.nav = {"works": {"ordinary": {}}, "directories": {}, "strings": {}, "recognition": {}}
        self.catalog = {"languages": {}, "items": [], "categories": [{"id": "games"}]}
        ordinary = dict(id="ordinary", category="games", pages=1, editions={},
                        i18n={}, localized={"en": {}}, title_en="fallback-title",
                        contributor_credit="Public credit", submitter_email="PRIVATE-EMAIL",
                        private_submission="PRIVATE-ORIGIN")
        universal = dict(id="universal", category="games", pages=1, editions={})
        self.catalog["items"] += [ordinary, universal]
        for lang in LANGS:
            self.nav["directories"][lang] = f"browse/{lang}/"
            self.nav["recognition"][lang] = dict(path=f"recognition/{lang}/", label="Rank", byline="By")
            self.nav["strings"][lang] = ["Details", "</script><plain>"]
            self.nav["works"]["ordinary"][lang] = f"works/ordinary/{lang}/"
            self.catalog["languages"][lang] = {"native": lang}
            for path in (self.nav["directories"][lang], self.nav["recognition"][lang]["path"],
                         self.nav["works"]["ordinary"][lang]):
                self.write(path + "index.html", "stub")
            ordinary["editions"][lang] = self.ed("ordinary", lang)
            ordinary["i18n"][lang] = {"title": "Exact " + lang, "summary": "Keep ä & text",
                                      "instructions": "Print at actual size", "original_name": "PRIVATE-NAME"}
        universal["editions"]["universal"] = self.ed("universal", "universal")

    def write(self, relative, value):
        path = self.site / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value, encoding="utf-8")

    def ed(self, slug, lang):
        path = f"printables/games/{slug}/" + (f"editions/{lang}/" if lang != "universal" else "")
        for name in ("printable.pdf", "preview.png"):
            self.write(path + name, "fixture stub")
        return dict(lang=lang, pdf=path+"printable.pdf", preview=path+"preview.png", pdf_kb=12)

    def prepare(self):
        self.write("catalog.json", json.dumps(self.catalog))
        self.write("data.js", f"window.AWESOME_A4_DATA={json.dumps(self.catalog)};\n")
        self.write("discovery-data.js", f"window.A4_DISCOVERY = {json.dumps(self.nav)};\n")

    def test_projection_and_legacy(self):
        self.prepare()
        legacy = {f: (self.site/f).read_bytes() for f in ("data.js", "discovery-data.js", "gallery.js", "gallery-locales.js")}
        stage(self.site)
        pins = check(self.site)
        self.assertEqual(pins["works"], 2)
        self.assertEqual(len(pins["generated_files"]), 14)
        for f, content in legacy.items():
            self.assertEqual((self.site/f).read_bytes(), content)
        for file in (self.site/"gallery-data-v1").iterdir():
            self.assertNotIn("PRIVATE-", file.read_text())
        page = (self.site/"index.html").read_text()
        self.assertNotIn("</script><plain>", page)
        self.assertEqual(json.loads((self.site/"gallery-data-v1/en.json").read_text())["items"][0]["title"], "fallback-title")
        self.assertEqual(json.loads((self.site/"gallery-data-v1/ar.json").read_text())["items"][0]["title"], "Exact ar")

    def test_hook_rolls_back_all_gallery_outputs_if_readback_fails(self):
        self.prepare()
        expected_home = (self.site / "index.html").read_bytes()
        with patch("check_gallery_v1.check", side_effect=ValueError("simulated readback failure")):
            with self.assertRaisesRegex(ValueError, "simulated readback"):
                stage_pages_gallery(self.site)
        self.assertEqual((self.site / "index.html").read_bytes(), expected_home)
        for path in ("gallery-data-v1", "gallery-player-v1.js", "gallery-chrome-v1.js"):
            self.assertFalse((self.site/path).exists())
        self.assertTrue((self.site/"data.js").is_file())

    def test_casefold_collision_and_foreign_edition(self):
        self.catalog["items"][1]["id"] = "ORDINARY"
        self.prepare()
        with self.assertRaisesRegex(ValueError, "colliding"):
            stage(self.site)

    def test_requires_exact_pdf_identity(self):
        self.catalog["items"][0]["editions"]["en"]["pdf"] = self.catalog["items"][0]["editions"]["fr"]["pdf"]
        self.prepare()
        with self.assertRaisesRegex(ValueError, "identity"):
            stage(self.site)

    def test_rejects_staged_conflicts(self):
        self.prepare()
        self.write("gallery-data-v1/en.json", "occupied")
        with self.assertRaisesRegex(ValueError, "overwrite"):
            stage(self.site)
        self.assertEqual((self.site/"gallery-data-v1/en.json").read_text(), "occupied")


if __name__ == "__main__":
    unittest.main()
