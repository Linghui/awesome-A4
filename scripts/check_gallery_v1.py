"""Read back the staged Pages artifact against its unchanged eager catalog."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import json
import re
from stage_gallery_v1 import LANGS, ITEM_KEYS, FIELDS, assignment


class RootPage(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.scripts = []
        self.read_map = False
        self.manifest = ""
        self.feed(page)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script":
            if "src" in attrs:
                self.scripts.append(attrs["src"])
            if attrs.get("id") == "gallery-shard-map":
                self.read_map = True

    def handle_data(self, text):
        if self.read_map:
            self.manifest += text

    def handle_endtag(self, tag):
        if tag == "script":
            self.read_map = False


def check(site):
    page = RootPage((site / "index.html").read_text(encoding="utf-8"))
    manifest = json.loads(page.manifest)
    assert manifest["schema"] == 1 and set(manifest["locales"]) == set(LANGS)
    assert {"page-share.js", "a4-analytics.js?v=1"} <= set(page.scripts)
    for name in ("gallery-player-v1.js", "gallery-chrome-v1.js"):
        matching = [src for src in page.scripts if src.partition("?")[0] == name]
        assert len(matching) == 1, f"Expected exactly one staged gallery script: {name}"
        assert re.fullmatch(rf"{re.escape(name)}(?:\?v=[A-Za-z0-9._-]+)?", matching[0]), (
            f"Invalid cache version on staged gallery script: {name}"
        )
    assert not any(s.split("?")[0] in ("data.js", "discovery-data.js", "gallery-locales.js", "gallery.js") for s in page.scripts)
    assert (site / "gallery-player-v1.js").read_bytes() == (site / "gallery.js").read_bytes()
    assert not assignment(site / "gallery-chrome-v1.js", "A4_LOCALES")["items"]
    catalog = json.loads((site / "catalog.json").read_text(encoding="utf-8"))
    assert catalog == assignment(site / "data.js", "AWESOME_A4_DATA")
    discovery = assignment(site / "discovery-data.js", "A4_DISCOVERY")
    has_universal = any("universal" in row["editions"] for row in catalog["items"])
    assert manifest["universal"] == has_universal
    expected_paths = {lang + suffix + ".json" for lang in LANGS
                      for suffix in (("", "-universal") if has_universal else ("",))}
    assert {p.name for p in (site / "gallery-data-v1").iterdir()} == expected_paths
    allowable = set(ITEM_KEYS + FIELDS + ("pdf", "preview", "lang", "pdf_kb", "work"))
    pins = {}
    for locale in LANGS:
        nav = manifest["locales"][locale]
        assert nav["directory"] == f"browse/{locale}/"
        assert nav["rank"]["path"] == f"recognition/{locale}/"
        for universal in ([False, True] if has_universal else [False]):
            file = site / "gallery-data-v1" / (locale + ("-universal" if universal else "") + ".json")
            raw = file.read_bytes()
            blob = json.loads(raw)
            editions = [(item, item["editions"].get("universal") if universal else
                         (item["editions"].get(locale) or item["editions"].get("universal")))
                        for item in catalog["items"]]
            editions = [(item, ed) for item, ed in editions if ed]
            assert (blob["schema"], blob["locale"], blob["universal"]) == (1, locale, universal)
            assert [row["id"] for row in blob["items"]] == [item["id"] for item, _ in editions]
            for row, (item, ed) in zip(blob["items"], editions):
                assert not set(row) - allowable
                for key in ("pdf", "preview", "lang", "pdf_kb"):
                    assert row[key] == ed[key]
                for key in ITEM_KEYS:
                    assert row.get(key) == item.get(key)
                assert row.get("work") == discovery["works"].get(item["id"], {}).get(locale)
                assert (site / row["pdf"]).is_file() and (site / row["preview"]).is_file()
            pins[file.name] = {"items": len(editions), "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}
    return {"schema": 1, "works": len(catalog["items"]), "generated_files": pins}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    print(json.dumps(check(parser.parse_args().site), indent=2))
