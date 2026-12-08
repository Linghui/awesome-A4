#!/usr/bin/env python3
"""Render the 1-sheet 8-page pocket book of The Necklace (public domain)."""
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
    <ellipse cx="40" cy="22" rx="24" ry="7" stroke-width="0.7" stroke="#777"/>
    <path d="M16 22c0 14 10 26 24 26s24-12 24-26" stroke-width="0.8"/>
    <g stroke-width="0.5">
      <circle cx="40" cy="48" r="2.4" fill="#fff"/><circle cx="40" cy="48" r="0.6" fill="#111" stroke="none"/>
      <circle cx="33" cy="45" r="1.7"/><circle cx="47" cy="45" r="1.7"/>
      <circle cx="27" cy="40" r="1.6"/><circle cx="53" cy="40" r="1.6"/>
      <circle cx="22" cy="34" r="1.5"/><circle cx="58" cy="34" r="1.5"/>
      <circle cx="19" cy="28" r="1.4"/><circle cx="61" cy="28" r="1.4"/>
    </g>
    <rect x="56" y="8" width="16" height="22" rx="8" stroke-width="0.8"/>
    <path d="M64 8v22" stroke-width="0.4"/>
    <path d="M58 32l2 6M70 32l-2 6" stroke-width="0.7"/>
    <path d="M10 62h60" stroke-width="1"/>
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
