#!/usr/bin/env python3
"""Render the 1-sheet 8-page pocket book of The Last Leaf (public domain)."""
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
    <g stroke-width="0.55" stroke="#777">
      <path d="M4 10h72M4 20h72M4 30h72M4 40h72M4 50h72M4 60h72"/>
      <path d="M14 10v10M34 10v10M54 10v10M74 10v10M24 20v10M44 20v10M64 20v10M14 30v10M34 30v10M54 30v10M74 30v10M24 40v10M44 40v10M64 40v10M14 50v10M34 50v10M54 50v10M74 50v10M24 60v10M44 60v10M64 60v10"/>
    </g>
    <g stroke-width="1.1">
      <rect x="54" y="7" width="20" height="23"/>
      <path d="M64 7v23M54 18.5h20"/>
    </g>
    <path d="M9 68c2-12 7-23 15-31 4-4 8-7 13-9" stroke-width="1.2"/>
    <g stroke-width="0.95">
      <path d="M16 51c-5-4-6-9-1-11 5 1 8 5 7 9-2 2-4 3-6 2z"/>
      <path d="M23 39c-3-6-1-11 4-10 4 3 4 8 1 11-2 1-4 1-5-1z"/>
      <path d="M31 27c0-7 4-11 8-8 3 4 1 9-3 10-2 1-4 0-5-2z"/>
      <path d="M37 18c4-5 9-6 11-2 1 4-3 8-7 7-2-1-4-3-4-5z"/>
    </g>
    <path d="M4 68h72" stroke-width="1.1"/>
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
        assert html.count('class="panel-inner') == 8, (source.stem, html.count('class="panel-inner'))
        assert "cover-panel" in html and "back-panel" in html
    assert seen == {"en", "zh", "fr", "es", "sw", "pt", "ar"}
    return {"languages": len(seen), "panels_per_sheet": 8, "pages": 8}


def main() -> None:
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
