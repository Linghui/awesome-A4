#!/usr/bin/env python3
"""Render the 1-sheet 8-page pocket book of The Gift of the Magi (public domain)."""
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
    <circle cx="26" cy="38" r="17" stroke-width="1.2"/>
    <circle cx="26" cy="38" r="13.5" stroke-width="0.5" stroke="#777"/>
    <rect x="23" y="16" width="6" height="4" rx="1" stroke-width="0.9"/>
    <path d="M26 38v-8M26 38l6 3" stroke-width="1"/>
    <circle cx="26" cy="38" r="1" fill="#111" stroke="none"/>
    <path d="M8 38h4M40 38h-4M26 56v-3M26 23v-3" stroke-width="0.8"/>
    <g stroke-width="0.9">
      <path d="M52 24h22v10H52z"/>
      <path d="M53 27h20M53 30h20M53 33h20" stroke-width="0.55"/>
      <path d="M52 24v10M74 24v10" stroke-width="1"/>
    </g>
    <path d="M52 52c7-5 14 4 21-1 4-3 1-7-2-5-4 3 1 9 6 8" stroke-width="0.8" stroke="#777"/>
    <path d="M46 62h28" stroke-width="1"/>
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
