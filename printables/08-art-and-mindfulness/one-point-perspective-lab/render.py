#!/usr/bin/env python3
"""Render a one-point perspective room lab with a checked vanishing-point geometry."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
FRAME = (10.0, 10.0, 150.0, 80.0)
VP = (80.0, 52.0)
SCALE = 0.4


def scaled(pt):
    return (VP[0] + SCALE * (pt[0] - VP[0]), VP[1] + SCALE * (pt[1] - VP[1]))


OUTER = [(FRAME[0], FRAME[1]), (FRAME[2], FRAME[1]), (FRAME[2], FRAME[3]), (FRAME[0], FRAME[3])]
BACK = [scaled(p) for p in OUTER]


def collinear(a, b, c, tol=1e-9):
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) < tol


def verify():
    assert FRAME == (10.0, 10.0, 150.0, 80.0)
    assert VP == (80.0, 52.0) and SCALE == 0.4
    EXPECT = [(52.0, 35.2), (108.0, 35.2), (108.0, 63.2), (52.0, 63.2)]
    assert all(abs(a[0] - b[0]) < 1e-9 and abs(a[1] - b[1]) < 1e-9 for a, b in zip(BACK, EXPECT))
    for i in range(4):
        assert collinear(OUTER[i], BACK[i], VP), i
        assert collinear(OUTER[(i + 1) % 4], BACK[(i + 1) % 4], VP), i
    assert BACK[0][1] == BACK[1][1] and BACK[2][1] == BACK[3][1]
    assert FRAME[0] + FRAME[2] == 160 and VP[0] * 2 == 160
    files = sorted((HERE / "translations").glob("*.json"))
    assert len(files) == 7
    for p in files:
        t = json.loads(p.read_text(encoding="utf-8"))
        for key in ("title", "summary", "instructions", "step1", "step2", "step3", "step4",
                    "label_horizon", "label_vp", "label_back", "rules_heading", "rule1", "rule2",
                    "rule3", "rule4", "practice_heading", "p1", "p2", "p3", "check_heading",
                    "check1", "check2", "check3", "tag"):
            assert str(t.get(key, "")).strip(), (p.stem, key)
        html = render_doc(t, p.stem)
        assert "href" not in html
    return {"depth_lines": 4, "scale": SCALE}


def room_svg(t, guides):
    out = ['<svg class="room" viewBox="0 0 160 90" style="width:160mm;height:90mm" direction="ltr">']
    out.append(f'<rect x="{FRAME[0]}" y="{FRAME[1]}" width="{FRAME[2]-FRAME[0]}" height="{FRAME[3]-FRAME[1]}" fill="none" stroke="#111" stroke-width="1.1"/>')
    out.append(f'<line x1="4" y1="{VP[1]}" x2="156" y2="{VP[1]}" stroke="#777" stroke-width="0.5" stroke-dasharray="2,2"/>')
    if guides:
        out.append(f'<rect x="{BACK[0][0]}" y="{BACK[0][1]}" width="{BACK[1][0]-BACK[0][0]}" height="{BACK[3][1]-BACK[0][1]}" fill="none" stroke="#111" stroke-width="1"/>')
        for i in range(4):
            out.append(f'<line x1="{OUTER[i][0]}" y1="{OUTER[i][1]}" x2="{BACK[i][0]}" y2="{BACK[i][1]}" stroke="#111" stroke-width="0.7"/>')
    out.append(f'<circle cx="{VP[0]}" cy="{VP[1]}" r="1.6" fill="#111"/>')
    out.append(f'<text x="5" y="{VP[1]+4.2}" font-size="3" fill="#555" stroke="none" font-family="sans-serif">{escape(t["label_horizon"])}</text>')
    out.append(f'<text x="{VP[0]+3.4}" y="{VP[1]-2.6}" font-size="3" fill="#555" stroke="none" font-family="sans-serif">{escape(t["label_vp"])}</text>')
    if guides:
        out.append(f'<text x="63" y="59.4" font-size="3" fill="#555" stroke="none" font-family="sans-serif">{escape(t["label_back"])}</text>')
    out.append("</svg>")
    return "".join(out)


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.2mm;margin-bottom:2.4mm}
h1{font-size:20pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.2pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.4pt;margin:0 0 1.2mm;font-weight:700}
.room{display:block;margin:0 auto;direction:ltr}
.steps{display:grid;grid-template-columns:1fr 1fr;gap:2mm 6mm;margin:2mm 0 2.4mm}
.step{font-size:8.8pt;line-height:1.32}
.step b{display:inline-block;width:5mm;height:5mm;border:.8pt solid #111;border-radius:50%;text-align:center;font-size:7.4pt;line-height:4.6mm;margin-inline-end:1.6mm}
.rules{border:.7pt solid #555;padding:2mm 2.6mm;margin-bottom:2.4mm}
.rules ul{margin:0;padding-inline-start:4.6mm;font-size:8.8pt;line-height:1.34}
.prac{font-size:9pt;line-height:1.5;margin:0 0 1.2mm}
.check{border:.7pt solid #555;padding:2mm 2.6mm;margin-top:2.4mm}
.check ul{margin:0;padding-inline-start:4.6mm;font-size:8.8pt;line-height:1.4}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    steps = "".join(f'<div class="step"><b>{i}</b>{escape(t[f"step{i}"])}</div>' for i in range(1, 5))
    rules = "".join(f"<li>{escape(t[f'rule{i}'])}</li>" for i in range(1, 5))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    {room_svg(t, True)}
    <div class="steps">{steps}</div>
    <div class="rules"><h2>{escape(t['rules_heading'])}</h2><ul>{rules}</ul></div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    checks = "".join(f"<li>{escape(t[f'check{i}'])}</li>" for i in range(1, 4))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['practice_heading'])}</h1><p class="lead">{escape(t['summary'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    {room_svg(t, False)}
    <h2>{escape(t['practice_heading'])}</h2>
    <p class="prac">1. {escape(t['p1'])}</p>
    <p class="prac">2. {escape(t['p2'])}</p>
    <p class="prac">3. {escape(t['p3'])}</p>
    <div class="check"><h2>{escape(t['check_heading'])}</h2><ul>{checks}</ul></div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 2</span></footer>
  </section>"""


def render_doc(t, lang):
    direction = "rtl" if lang == "ar" else "ltr"
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(t['title'])}</title><style>{CSS}</style></head>
<body>{page1(t)}{page2(t)}</body>
</html>
"""


def main():
    print(verify())
    for path in sorted((HERE / "translations").glob("*.json")):
        t = json.loads(path.read_text(encoding="utf-8"))
        out = EDITIONS / path.stem
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(render_doc(t, path.stem), encoding="utf-8")


if __name__ == "__main__":
    main()
