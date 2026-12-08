#!/usr/bin/env python3
"""Render the 1-sheet 8-page pocket book of The Happy Prince (public domain)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from zine_maker import render_zine_html

COVER_SVG = """
<svg viewBox="0 0 80 74" width="74" height="68" xmlns="http://www.w3.org/2000/svg">
  <g fill="none" stroke="#111" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="63" cy="13" r="5" stroke-width="1"/>
    <path d="M14 14l1.3 2.8 2.8 1.3-2.8 1.3L14 22.2l-1.3-2.8-2.8-1.3 2.8-1.3z" stroke-width="0.7"/>
    <g stroke-width="1.1">
      <path d="M40 9l9.5 10.5L40 35.5 30.5 19.5z"/>
      <path d="M30.5 19.5H49.5M36 9.6l4 9.9 4-9.9M35.6 22.3l4.4 10.8 4.4-10.8" stroke-width="0.6"/>
    </g>
    <g stroke-width="0.85">
      <path d="M9 46c3.5-3 7.5-3 11 0M57 40c3-2.5 6-2.5 9 0M57 43.5c2.3-1.6 4.6-1.6 7 0"/>
    </g>
    <path d="M6 60h68M12 60V51h7v9M23 60V45h8v15M35 60V53h6v7M45 60V43h9v17M58 60V49h8v11" stroke-width="0.9"/>
    <path d="M14.5 54.5h2M14.5 57.5h2M25.5 49h2M25.5 52.5h2M25.5 56h2M48 47h2M48 51h2M48 55h2M61.5 53h2M61.5 56.5h2" stroke-width="0.55"/>
  </g>
</svg>
"""



def verify():
    seen = set()
    for source in sorted((HERE / "translations").glob("*.json")):
        spec = json.loads(source.read_text(encoding="utf-8"))
        seen.add(source.stem)
        nums = sorted(int(page["num"]) for page in spec["pages"])
        assert nums == [2, 3, 4, 5, 6, 7], (source.stem, nums)
        assert len(spec.get("fold_labels", [])) == 6, source.stem
        assert spec.get("cover_title", "").strip(), source.stem
        assert spec.get("cover_subtitle", "").strip(), source.stem
        for page in spec["pages"]:
            assert page.get("title", "").strip(), (source.stem, page.get("num"))
            assert "<p>" in page.get("body_html", ""), (source.stem, page.get("num"))
    assert seen == {"en", "zh", "fr", "es", "sw", "pt", "ar"}, seen


def main() -> None:
    verify()
    for source in sorted((HERE / "translations").glob("*.json")):
        spec = json.loads(source.read_text(encoding="utf-8"))
        spec["cover_svg"] = COVER_SVG
        html = render_zine_html(spec, source.stem)
        out = HERE / "editions" / source.stem
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()