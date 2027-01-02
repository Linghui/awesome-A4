import unittest
from pathlib import Path


class ReadingCircleLinksTest(unittest.TestCase):
    def test_reading_circle_links_point_to_canonical_works_routes(self):
        root = Path(__file__).resolve().parent.parent / "docs" / "reading-circle"
        pages = list(root.glob("*/index.html"))
        self.assertEqual(len(pages), 7)
        for page in pages:
            lang = page.parent.name
            html = page.read_text(encoding="utf-8")
            self.assertNotIn("source.html", html, f"{page} still links to raw source.html")
            self.assertIn(f"../../works/family-paper-symbol-bingo/{lang}/", html)
            self.assertIn(f"../../works/find-evidence-in-a-short-story/{lang}/", html)
            self.assertIn(f"../../works/visual-turn-taking-cards-for-a-group/{lang}/", html)


if __name__ == "__main__":
    unittest.main()
