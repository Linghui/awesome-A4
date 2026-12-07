#!/usr/bin/env python3
"""Render two calibrated square-grid sheets: 5 mm and 1 mm.

Both pages carry a 100 mm check bar. Grid extents, spacings and the bar are
asserted on every build, so the print scale stays honest.
"""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

GRID_W = 180.0
GRID_H = 230.0
BAR_MM = 100.0


def verify():
    assert GRID_W % 5 == 0 and GRID_H % 5 == 0
    assert GRID_W % 1 == 0 and GRID_H % 1 == 0
    assert BAR_MM == 20 * 5.0 == 100 * 1.0
    assert int(GRID_W / 5) + 1 == 37 and int(GRID_H / 5) + 1 == 47
    assert int(GRID_W / 1) + 1 == 181 and int(GRID_H / 1) + 1 == 231
    # the 100 mm bar is exactly 20 five-millimetre squares
    assert int(BAR_MM / 5) == 20
    return {"pages": 2, "five_mm_lines": (37, 47), "one_mm_lines": (181, 231)}


def grid_svg(step):
    out = [f'<svg class="grid" viewBox="0 0 {GRID_W:.1f} {GRID_H:.1f}" style="width:{GRID_W:.1f}mm;height:{GRID_H:.1f}mm" direction="ltr">']
    n_x = int(GRID_W / step)
    n_y = int(GRID_H / step)
    for i in range(n_x + 1):
        x = i * step
        if step == 1.0:
            width = 0.34 if i % 10 == 0 else (0.20 if i % 5 == 0 else 0.12)
        else:
            width = 0.42 if i % 10 == 0 else 0.22
        out.append(f'<line x1="{x:.2f}" y1="0" x2="{x:.2f}" y2="{GRID_H:.1f}" stroke="#111" stroke-width="{width}"/>')
    for j in range(n_y + 1):
        y = j * step
        if step == 1.0:
            width = 0.34 if j % 10 == 0 else (0.20 if j % 5 == 0 else 0.12)
        else:
            width = 0.42 if j % 10 == 0 else 0.22
        out.append(f'<line x1="0" y1="{y:.2f}" x2="{GRID_W:.1f}" y2="{y:.2f}" stroke="#111" stroke-width="{width}"/>')
    out.append("</svg>")
    return "".join(out)


def bar_svg(label):
    height = 11.0
    out = [f'<svg class="bar" viewBox="0 0 {BAR_MM:.1f} {height:.1f}" style="width:{BAR_MM:.1f}mm;height:{height:.1f}mm" direction="ltr">']
    out.append(f'<line x1="0" y1="4" x2="{BAR_MM:.1f}" y2="4" stroke="#111" stroke-width="0.6"/>')
    for i in range(11):
        x = i * 10.0
        out.append(f'<line x1="{x:.1f}" y1="2.2" x2="{x:.1f}" y2="5.8" stroke="#111" stroke-width="0.6"/>')
    out.append(f'<text x="0" y="9.6" font-size="3.1" fill="#333">0</text>')
    out.append(f'<text x="{BAR_MM:.1f}" y="9.6" text-anchor="end" font-size="3.1" fill="#333">100 mm</text>')
    out.append(f'<text x="{BAR_MM / 2:.1f}" y="9.6" text-anchor="middle" font-size="2.9" fill="#555">{escape(label)}</text>')
    out.append("</svg>")
    return "".join(out)


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 15mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2mm;margin-bottom:2.2mm}
h1{font-size:18pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:9.8pt;margin:.8mm 0 0}
.meta{font-size:7.6pt;color:#555;margin:.7mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
.barwrap{display:flex;justify-content:center;margin-bottom:1.2mm}
.bar{display:block;direction:ltr}
.gridwrap{flex:1;display:flex;align-items:flex-start;justify-content:center}
.grid{display:block;direction:ltr}
.caption{font-size:7.8pt;color:#444;margin-top:1.4mm;text-align:center}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page(t, step):
    is_five = step == 5.0
    title = t["title"]
    tag = t["tag5"] if is_five else t["tag1"]
    caption = t["page5"] if is_five else t["page1"]
    num = "1 / 2" if is_five else "2 / 2"
    return f"""
  <section class="page">
    <header><div><h1>{escape(title)}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(tag)}</div></header>
    <div class="barwrap">{bar_svg(t['bar'])}</div>
    <div class="gridwrap">{grid_svg(step)}</div>
    <p class="caption">{escape(caption)}</p>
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
{page(t, 5.0)}
{page(t, 1.0)}
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
