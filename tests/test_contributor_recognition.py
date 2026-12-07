import json
import shutil
import sys
import tempfile
import unittest
from html import escape
from urllib.parse import parse_qs, urlsplit
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))

from build_discovery import build_discovery
from build_contribute import COPY, IDEA_FORM, LANGS, render
from contributor_credits import load_public_credits


class RecognitionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.docs=self.root/"docs"
        self.docs.mkdir()
        shutil.copyfile(REPO/"docs/gallery-locales.js",self.docs/"gallery-locales.js")
        self.register=self.root/"intake/contributor-credits.json"
        self.register.parent.mkdir()
        self.langs=("en","zh","fr","es","sw","pt","ar")
        self.slug="review-fixture"
        relative=f"printables/example/{self.slug}"
        (self.root/relative).mkdir(parents=True)
        (self.root/relative/"test.pdf").write_bytes(b"%PDF-token-for-document-generator-fixture")
        self.item={
            "id":self.slug,
            "path":relative,
            "pages":1,
            "license":"CC0-1.0",
            "contributor_credit":"SUBMISSION FIELD: DO NOT SHOW",
            "editions":{lang:{"pdf":relative+"/test.pdf"} for lang in self.langs},
            "i18n":{lang:{"title":"A test work","summary":"Layout-only fixture."} for lang in self.langs},
        }

    def run_pages(self):
        return build_discovery(self.root,{"items":[self.item]})

    def test_missing_opt_in_does_not_publish_submitted_name(self):
        self.run_pages()
        work=(self.docs/f"works/{self.slug}/en/index.html").read_text()
        self.assertNotIn("SUBMISSION FIELD",work)
        self.assertNotIn('class="work-contributor"',work)

    def test_approved_name_is_escaped(self):
        name='نور <img src=x onerror="alert(1)">'
        self.register.write_text(json.dumps({self.slug:{"display_name":name,"consent":True}}))
        manifest=self.run_pages()
        for lang in self.langs:
            work=(self.docs/f"works/{self.slug}/{lang}/index.html").read_text()
            self.assertNotIn("<img src=x",work)
            self.assertIn(f'<bdi dir="auto">{escape(name,quote=True)}</bdi>',work)
            self.assertIn('class="work-contributor"',work)
            self.assertIn(manifest["recognition"][lang]["byline"],work)

    def test_rank_pages_localize_without_counts(self):
        manifest=self.run_pages()
        self.assertEqual(set(manifest["recognition"]),set(self.langs))
        for lang in self.langs:
            rank=(self.docs/f"recognition/{lang}/index.html").read_text()
            wanted_direction="rtl" if lang=="ar" else "ltr"
            self.assertIn(f'<html lang="{lang}" dir="{wanted_direction}"',rank)
            self.assertIn('class="recognition-empty"',rank)
            self.assertIn(f'href="../../contribute/{lang}/"',rank)
            self.assertIn(f'issues/new?template=a4-content-suggestion-{lang}.md',rank)
            self.assertIn('<meta name="robots" content="noindex">',rank)
            self.assertNotIn("<table",rank)

    def test_localized_intake_templates(self):
        templates = REPO / ".github/ISSUE_TEMPLATE"
        self.assertTrue((templates / "a4-content-suggestion.md").is_file())
        expected_account = {
            "en": "sign in to GitHub", "zh": "登录 GitHub", "fr": "connectez-vous à GitHub",
            "es": "inicia sesión en GitHub", "sw": "ingia kwenye GitHub",
            "pt": "entre na sua conta do GitHub", "ar": "سجّل الدخول إلى GitHub",
        }
        for lang, (tag, _) in LANGS.items():
            with self.subTest(lang=lang):
                source = render(lang, COPY[lang])
                form_url = IDEA_FORM.format(lang=lang)
                url = urlsplit(form_url)
                self.assertEqual((url.scheme, url.netloc, url.path),
                                 ("https", "github.com", "/Linghui/awesome-A4/issues/new"))
                self.assertIn(f'href="{form_url}"', source)
                self.assertIn(expected_account[lang], source)
                self.assertIn(f'<html lang="{tag}" dir="{"rtl" if lang == "ar" else "ltr"}">', source)
                draft = templates / parse_qs(url.query)["template"][0]
                raw = draft.read_text(encoding="utf-8")
                self.assertIn('title: "[A4 idea] "', raw)
                self.assertTrue(raw.startswith("---\nname: "))
                self.assertEqual(sum(x.startswith("- **") for x in raw.splitlines()), 6)
                self.assertIn("GitHub", raw)
                self.assertIn("PDF", raw)

    def test_register_rejects_false_and_unapproved_fields(self):
        for record in ({"display_name":"Example","consent":False},
                       {"display_name":"Example","consent":1},
                       {"display_name":"Example","consent":True,"email":"not-public@example.invalid"},
                       {"display_name":"  Example  ","consent":True},
                       {"display_name":"abc\u202Ede","consent":True},
                       {"display_name":"\n","consent":True}):
            with self.subTest(record):
                self.register.write_text(json.dumps({self.slug:record}))
                with self.assertRaises(ValueError):
                    load_public_credits(self.root)

    def test_register_rejects_duplicate_keys(self):
        self.register.write_text('{"fixture":{"display_name":"X","display_name":"Y","consent":true}}')
        with self.assertRaises(ValueError):
            load_public_credits(self.root)


if __name__=="__main__":
    unittest.main()
