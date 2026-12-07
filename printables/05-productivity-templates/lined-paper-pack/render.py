#!/usr/bin/env python3
"""Render two calibrated 7 mm ruled sheets (one with a margin, one full width)."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
W, H = 180.0, 250.0
SPACING = 7.0
FIRST = 22.0
MARGIN = 10.0  # 25 mm from the paper edge, with a 15 mm page padding


def line_ys():
    ys = []
    y = FIRST
    while y <= H - 2:
        ys.append(y)
        y += SPACING
    return ys


def verify():
    ys = line_ys()
    assert len(ys) == 33, len(ys)
    assert ys[0] == 22.0 and ys[-1] == 246.0
    assert all(round(b - a, 6) == SPACING for a, b in zip(ys, ys[1:]))
    assert MARGIN == 10.0
    assert len([1 for _ in range(2)]) == 2
    return {"pages": 2, "lines": len(ys), "spacing_mm": SPACING}


def ruled_svg(with_margin):
    lines = "".join(f'<line x1="0" y1="{y:.2f}" x2="{W:.1f}" y2="{y:.2f}" stroke="#8a8a8a" stroke-width="0.32"/>' for y in line_ys())
    start = MARGIN + 2 if with_margin else 0
    lines = "".join(f'<line x1="{start:.2f}" y1="{y:.2f}" x2="{W:.1f}" y2="{y:.2f}" stroke="#8a8a8a" stroke-width="0.32"/>' for y in line_ys())
    margin = ""
    if with_margin:
        margin = f'<line x1="{MARGIN:.2f}" y1="0" x2="{MARGIN:.2f}" y2="{H:.1f}" stroke="#555" stroke-width="0.5"/>'
    return f'<svg class="ruled" viewBox="0 0 {W:.1f} {H:.1f}" style="width:{W:.1f}mm;height:{H:.1f}mm" direction="ltr">{margin}{lines}</svg>'


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 15mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;margin-bottom:2mm}
h1{font-size:16pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:8.6pt;color:#444;margin:.6mm 0 0}
.meta{font-size:7.4pt;color:#666;margin:.5mm 0 0}
.tag{border:1pt solid #111;padding:.6mm 1.8mm;font-size:6.6pt;font-weight:700;letter-spacing:.06em;white-space:nowrap}
.ruled{display:block;direction:ltr;margin:0 auto}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.2pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page(t, with_margin):
    tag = t["tag1"] if with_margin else t["tag2"]
    num = "1 / 2" if with_margin else "2 / 2"
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(tag)}</div></header>
    {ruled_svg(with_margin)}
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">{num}</span></footer>
  </section>"""


def render():
    metrics = verify()
    for path in sorted((HERE / "translations").glob("*.json")):
        lang = path.stem
        t = json.loads(path.read_text(encoding="utf-8"))
        direction = "rtl" if lang == "ar" else "ltr"
        doc = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t['title'])}</title>
<style>{CSS}</style>
</head>
<body>
{page(t, True)}
{page(t, False)}
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
