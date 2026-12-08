#!/usr/bin/env python3
"""Render the 1-sheet 8-page pocket book of The Open Window (public domain)."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from zine_maker import render_zine_html

COVER_SVG = """
<svg viewBox="0 0 80 74" width="74" height="68" xmlns="http://www.w3.org/2000/svg">
  <g fill="none" stroke="#111" stroke-linecap="round" stroke-linejoin="round">
    <rect x="7" y="6" width="38" height="52" stroke-width="1.1"/>
    <line x1="26" y1="6" x2="26" y2="58" stroke-width="0.9"/>
    <path d="M7 15h38M7 24h38M7 33h38M7 42h38M7 51h38" stroke-width="0.55" stroke="#777"/>
    <path d="M12 58v-9c0-3 4-3 4 0v9M36 58v-9c0-3 4-3 4 0v9" stroke-width="0.9"/>
    <path d="M2 6c3 8 3 18 0 26M50 6c-3 8-3 18 0 26" stroke-width="0.8"/>
    <path d="M2 64h76" stroke-width="1"/>
    <g stroke-width="0.9">
      <path d="M54 50v-7M58 50v-7M62 50v-7"/>
      <circle cx="54" cy="41" r="1.6"/><circle cx="58" cy="41" r="1.6"/><circle cx="62" cy="41" r="1.6"/>
      <path d="M51 34l40-6" stroke-width="0.7"/>
    </g>
    <path d="M47 58c4-3 8-3 12 0" stroke-width="0.7" stroke="#777"/>
  </g>
</svg>
"""


def plain(html):
    return re.sub(r"<[^>]+>", " ", html)


def verify():
    files = sorted((HERE / "translations").glob("*.json"))
    assert len(files) == 7, len(files)
    seen = set()
    for source in files:
        spec = json.loads(source.read_text(encoding="utf-8"))
        assert source.stem not in seen
        seen.add(source.stem)
        for key in ("cover_title", "cover_subtitle", "back_note", "license_line"):
            assert spec[key].strip(), (source.stem, key)
        pages = spec["pages"]
        assert [p["num"] for p in pages] == [2, 3, 4, 5, 6, 7], source.stem
        for page in pages:
            assert page["title"].strip() and page["kicker"].strip()
            text = plain(page["body_html"]).strip()
            assert 40 <= len(text) <= 900, (source.stem, page["num"], len(text))
            assert page["body_html"].count("<p>") == 2
        assert len(spec["fold_labels"]) == 6
        html = render_zine_html({**spec, "cover_svg": COVER_SVG}, source.stem)
        assert html.count('class="panel-inner') == 8
    assert seen == {"en", "zh", "fr", "es", "sw", "pt", "ar"}
    return {"languages": 7, "panels_per_sheet": 8}


def main():
    print(verify())
    for source in sorted((HERE / "translations").glob("*.json")):
        spec = json.loads(source.read_text(encoding="utf-8"))
        spec["cover_svg"] = COVER_SVG
        html = render_zine_html(spec, source.stem)
        if source.stem == "ar":
            html = html.replace('<html lang="ar">', '<html lang="ar" dir="rtl">', 1)
        out = HERE / "editions" / source.stem
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
