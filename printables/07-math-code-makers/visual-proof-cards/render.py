#!/usr/bin/env python3
"""Render five area proofs on one A4 poster."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
CAPTIONS = ["c1", "c2", "c3", "c4", "c5"]


def verify():
    files = sorted((HERE / "translations").glob("*.json"))
    assert len(files) == 7, len(files)
    for path in files:
        t = json.loads(path.read_text(encoding="utf-8"))
        for key in ["title", "summary", "instructions", "try_heading", "try_text", "tag"] + CAPTIONS:
            assert str(t.get(key, "")).strip(), (path.stem, key)
        html = render_doc(t, path.stem)
        assert html.count('class="card"') == 5
        assert "href" not in html
    assert 5 ** 2 - 3 ** 2 == (5 + 3) * (5 - 3) == 16
    assert (5 + 3) ** 2 == 5 ** 2 + 2 * 5 * 3 + 3 ** 2 == 64
    assert sum(2 * k - 1 for k in range(1, 5)) == 4 ** 2 == 16
    assert 2 * sum(range(1, 6)) == 5 * 6 == 30
    assert abs(sum(1 / 2 ** k for k in range(1, 20)) - 1) < 1e-5
    return {"cards": 5, "languages": 7}


def svg(body, w=50, h=36):
    return f'<svg class="diagram" viewBox="0 0 {w} {h}" style="width:{w}mm;height:{h}mm" direction="ltr"><g stroke="#111" stroke-width="0.5" fill="none">{body}</g></svg>'


def d1():
    b = ['<rect x="1" y="1" width="15" height="15" fill="#e6e6e6"/>',
         '<rect x="1" y="1" width="9" height="9" fill="#fff"/>',
         '<path d="M10 1v9H1" fill="#fff" stroke="#111"/>',
         '<rect x="18" y="6" width="24" height="6" fill="#e6e6e6"/>',
         '<path d="M17 9h-2M43 9h2" stroke-width="0.4"/>',
         '<text x="7" y="20" font-size="2.4" fill="#333" stroke="none">a</text>',
         '<text x="11" y="8" font-size="2.4" fill="#333" stroke="none">b</text>',
         '<text x="28" y="15.5" font-size="2.4" fill="#333" stroke="none">(a+b)(a-b)</text>']
    return svg("".join(b))


def d2():
    b = ['<rect x="1" y="1" width="24" height="24" fill="#fff"/>',
         '<rect x="1" y="1" width="15" height="15" fill="#e6e6e6"/>',
         '<rect x="16" y="1" width="9" height="15" fill="#f4f4f4"/>',
         '<rect x="1" y="16" width="15" height="9" fill="#f4f4f4"/>',
         '<rect x="16" y="16" width="9" height="9" fill="#e6e6e6"/>',
         '<text x="6" y="9" font-size="2.6" fill="#111" stroke="none">a²</text>',
         '<text x="18" y="9" font-size="2.6" fill="#111" stroke="none">ab</text>',
         '<text x="6" y="21" font-size="2.6" fill="#111" stroke="none">ab</text>',
         '<text x="18" y="21" font-size="2.6" fill="#111" stroke="none">b²</text>',
         '<path d="M1 16h24M16 1v24" stroke-dasharray="1,1"/>']
    return svg("".join(b))


def d3():
    b = []
    colors = ["#e6e6e6", "#f7f7f7", "#dcdcdc", "#fff"]
    # nested squares 7,5,3,1 cells at 2 mm
    sizes = [(0, 0, 7, 1), (2, 2, 5, 3), (4, 4, 3, 5), (6, 6, 1, 7)]
    for (x, y, size, odd) in sizes:
        b.append(f'<rect x="{1 + x * 2}" y="{1 + y * 2}" width="{size * 2}" height="{size * 2}" fill="{colors[odd % 4]}" stroke="#111"/>')
        b.append(f'<text x="{1 + x * 2 + size}" y="{1 + y * 2 + size + 0.8}" font-size="2.1" text-anchor="middle" fill="#111" stroke="none">{odd}</text>')
    b.append('<text x="1" y="32" font-size="2.2" fill="#333" stroke="none">1 + 3 + 5 + 7 = 16 = 4²</text>')
    return svg("".join(b))


def d4():
    b = []
    # 5 x 6 rectangle (cell 4 mm); lower-left staircase shaded, upper-right is its rotated copy
    for row in range(5):
        for col in range(row + 1):
            b.append(f'<rect x="{1 + col * 4}" y="{1 + row * 4}" width="4" height="4" fill="#e6e6e6"/>')
    for row in range(5):
        for col in range(row + 1, 6):
            b.append(f'<rect x="{1 + col * 4}" y="{1 + row * 4}" width="4" height="4" fill="#fff" stroke="#555" stroke-width="0.25"/>')
    b.append('<rect x="1" y="1" width="24" height="20" fill="none" stroke="#111" stroke-width="0.8"/>')
    b.append('<text x="26" y="11" font-size="2.4" fill="#333" stroke="none">5 × 6</text>')
    return svg("".join(b))


def d5():
    b = ['<rect x="1" y="1" width="24" height="24" fill="#fff"/>',
         '<rect x="1" y="1" width="12" height="24" fill="#dcdcdc"/>',
         '<rect x="13" y="1" width="6" height="24" fill="#ececec"/>',
         '<rect x="19" y="1" width="3" height="24" fill="#f6f6f6"/>',
         '<text x="4" y="13" font-size="2.4" fill="#111" stroke="none">1/2</text>',
         '<text x="14" y="13" font-size="2.2" fill="#111" stroke="none">1/4</text>',
         '<text x="19.4" y="13" font-size="1.8" fill="#111" stroke="none">1/8</text>']
    return svg("".join(b))


DIAGRAMS = [d1, d2, d3, d4, d5]
FORMULAS = {
    "c1": "a² − b² = (a + b)(a − b)",
    "c2": "(a + b)² = a² + 2ab + b²",
    "c3": "1 + 3 + 5 + … + (2n − 1) = n²",
    "c4": "1 + 2 + … + n = n(n + 1) / 2",
    "c5": "1/2 + 1/4 + 1/8 + … = 1",
}
CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;overflow:hidden}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.2mm;margin-bottom:2.6mm}
h1{font-size:20pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.2pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;align-content:start}
.card{border:.7pt solid #777;padding:2mm 2.2mm;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;gap:1.2mm;text-align:center;min-height:78mm}
.formula{font-size:9.2pt;font-weight:700;margin:0 0 1mm}
.caption{font-size:7.4pt;line-height:1.28;margin:0;color:#222}
.diagram{display:block;direction:ltr}
.try{border:.9pt solid #111;padding:2.4mm;display:flex;flex-direction:column;justify-content:center;gap:1.4mm;text-align:start}
.try h2{font-size:10pt;margin:0}
.try p{font-size:8pt;line-height:1.3;margin:0}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def render_doc(t, lang):
    direction = "rtl" if lang == "ar" else "ltr"
    cards = ""
    for caption, diagram in zip(CAPTIONS, DIAGRAMS):
        cards += f'<div class="card">{diagram()}<div class="formula"><bdi dir="ltr">{escape(FORMULAS[caption])}</bdi></div><p class="caption">{escape(t[caption])}</p></div>'
    cards += f'<div class="try"><h2>{escape(t["try_heading"])}</h2><p>{escape(t["try_text"])}</p><p><bdi dir="ltr">1 + 3 + 5 + 7 + 9 + 11 = ?</bdi></p></div>'
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(t['title'])}</title><style>{CSS}</style></head>
<body><section class="page">
<header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
<div class="cards">{cards}</div>
<footer style="margin-top:2mm;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555"><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 1</span></footer>
</section></body></html>"""


def main():
    print(verify())
    for path in sorted((HERE / "translations").glob("*.json")):
        t = json.loads(path.read_text(encoding="utf-8"))
        out = EDITIONS / path.stem
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(render_doc(t, path.stem), encoding="utf-8")


if __name__ == "__main__":
    main()
