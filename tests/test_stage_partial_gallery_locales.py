"""Test partial language projection against an actual small one-page PDF."""
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from stage_partial_gallery_locales import pilot_items, project_partial

class PartialGalleryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.site = Path(self.tmp.name).resolve()
        self.route = self.site / "language-pilots/ne"
        (self.route / "assets").mkdir(parents=True)
    def page(self, href="assets/alpha.pdf", lang="ne"):
        return (f'<html lang="{lang}"><article><h2>नेपाली शीर्षक</h2>'
                f'<p>नेपाली सारांश</p><p>Extra note</p><a href="{href}" download>PDF</a></article></html>')
    def test_reject_unsafe_or_wrong_routes(self):
        file = self.route / "index.html"
        for bad in ("https://example.org/assets/alpha.pdf", "../en/assets/alpha.pdf", "assets/../alpha.pdf"):
            file.write_text(self.page(bad), encoding="utf8")
            with self.assertRaises(ValueError):
                pilot_items(self.site, "ne")
        file.write_text(self.page(lang="en"), encoding="utf8")
        with self.assertRaises(ValueError):
            pilot_items(self.site, "ne")
    @unittest.skipUnless(shutil.which("pdftoppm") and shutil.which("pdfinfo"), "Poppler not installed")
    def test_only_pilot_link_becomes_real_selectable_shard_entry(self):
        from PIL import Image
        (self.route / "index.html").write_text(self.page(), encoding="utf8")
        Image.new("RGB",(350,495),"#ffffff").save(self.route / "assets/alpha.pdf", "PDF", resolution=42)
        c = {"items":[{"id": i, "category":"games","pages":1} for i in ("alpha","english-only")],
             "categories":[{"id":"games"}]}
        ui = {"categories":{"ne":{"games":"खेल"}}}
        a = project_partial(self.site,c,ui,"ne")
        self.assertEqual(a["categories"],[["games","खेल"]])
        self.assertEqual([r["id"] for r in a["items"]],["alpha"])
        (r,) = a["items"]
        self.assertEqual(r["lang"], "ne")
        self.assertEqual(r["summary"], "नेपाली सारांश")
        self.assertEqual(r["pdf"], "language-pilots/ne/assets/alpha.pdf")
        self.assertEqual(r["preview_pages"], ["language-gallery/ne/alpha/page-01.webp"])
        for f in (r["preview"],r["preview_pages"][0]):
            with Image.open(self.site/f) as im:
                self.assertEqual(im.format,"WEBP")
