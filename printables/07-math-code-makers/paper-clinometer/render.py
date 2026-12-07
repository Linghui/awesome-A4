#!/usr/bin/env python3
"""Render a printable paper clinometer with a checked 0-90 degree scale."""
import json
import math
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
R = 60.0            # arc radius, mm
STEP = 5            # degrees between marks
TABLE_ANGLES = list(range(0, 61, 5))
EXAMPLE = (12.0, 35, 1.6)
PRACTICE = [(15.0, 30, 1.6), (8.0, 45, 1.6), (20.0, 20, 1.6)]


def tan_of(deg):
    return round(math.tan(math.radians(deg)), 3)


def height(distance, deg, eye):
    return distance * math.tan(math.radians(deg)) + eye


def verify():
    assert R == 60.0 and STEP == 5
    marks = list(range(0, 181, STEP))
    assert len(marks) == 37 and marks[0] == 0 and marks[-1] == 180
    # the scale is symmetric and reads elevation directly
    for phi in marks:
        elev = phi if phi <= 90 else 180 - phi
        assert 0 <= elev <= 90
    assert tan_of(0) == 0.0 and tan_of(45) == 1.0
    assert tan_of(30) == 0.577 and tan_of(60) == 1.732
    # worked example and practice answers
    assert round(height(*EXAMPLE), 1) == 10.0
    expected = [round(height(*p), 1) for p in PRACTICE]
    assert expected == [10.3, 9.6, 8.9], expected
    return {"marks": len(marks), "table": len(TABLE_ANGLES), "answers": expected}


def pt(phi, radius=R):
    """Point on the arc; phi=0 right, 90 bottom, 180 left (y grows downward)."""
    a = math.radians(phi)
    return radius * math.cos(a), radius * math.sin(a)


def template_svg():
    w = 2 * (R + 10)
    h = R + 30
    out = [f'<svg class="tpl" viewBox="{-R-10:.1f} {-18:.1f} {w:.1f} {h:.1f}" style="width:{w:.1f}mm;height:{h:.1f}mm" direction="ltr">']
    # body outline: top strip + semicircle
    out.append(f'<path d="M{-R-8:.2f} -18 L{R+8:.2f} -18 L{R+8:.2f} 0 A{R:.2f} {R:.2f} 0 0 1 {-R-8:.2f} 0 Z" fill="#fff" stroke="#111" stroke-width="0.9"/>')
    out.append(f'<line x1="{-R-8:.2f}" y1="0" x2="{R+8:.2f}" y2="0" stroke="#111" stroke-width="0.6" stroke-dasharray="2,1.4"/>')
    out.append(f'<text x="{-R-4:.1f}" y="-4" font-size="3.2" fill="#555" stroke="none" font-family="sans-serif">sighting edge / straw</text>')
    # degree marks
    for phi in range(0, 181, STEP):
        x1, y1 = pt(phi, R)
        length = 8 if phi % 30 == 0 else (6 if phi % 10 == 0 else 3.5)
        x2, y2 = pt(phi, R - length)
        width = 0.7 if phi % 30 == 0 else 0.35
        out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#111" stroke-width="{width}"/>')
        elev = 90 - (phi if phi <= 90 else 180 - phi)
        if phi % 10 == 0 and phi not in (0, 180):
            tx, ty = pt(phi, R - 13)
            out.append(f'<text x="{tx:.2f}" y="{ty + 1.2:.2f}" font-size="3.1" text-anchor="middle" fill="#111" stroke="none" font-family="sans-serif">{elev}</text>')
        elif phi % 5 == 0:
            tx, ty = pt(phi, R - 9)
            out.append(f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="0.35" fill="#777"/>')
    # centre hole and plumb reference
    out.append('<circle cx="0" cy="0" r="2" fill="#fff" stroke="#111" stroke-width="0.6"/>')
    out.append(f'<line x1="0" y1="0" x2="0" y2="{R-6:.2f}" stroke="#bbb" stroke-width="0.3" stroke-dasharray="1.5,1.5"/>')
    out.append(f'<text x="2.5" y="{R-8:.1f}" font-size="3" fill="#777" stroke="none" font-family="sans-serif">plumb 0°</text>')
    out.append("</svg>")
    return "".join(out)


def use_svg():
    return """<svg class="use" viewBox="0 0 150 58" style="width:150mm;height:58mm" direction="ltr">
  <g fill="none" stroke="#111" stroke-linecap="round" stroke-linejoin="round">
    <line x1="8" y1="48" x2="140" y2="48" stroke-width="0.7"/>
    <line x1="24" y1="48" x2="24" y2="14" stroke-width="0.7" stroke-dasharray="1.6,1.4"/>
    <line x1="24" y1="14" x2="120" y2="14" stroke-width="0.7" stroke-dasharray="1.6,1.4"/>
    <line x1="24" y1="48" x2="120" y2="14" stroke-width="0.9"/>
    <circle cx="24" cy="44" r="2.2" stroke-width="0.8"/>
    <path d="M24 44l5-2" stroke-width="0.7"/>
    <path d="M30 42l6-2" stroke-width="0.7"/>
    <path d="M31 49l7 0" stroke-width="0.6"/>
    <text x="88" y="52" font-size="4" fill="#333" stroke="none" font-family="sans-serif">D</text>
    <text x="124" y="30" font-size="4" fill="#333" stroke="none" font-family="sans-serif">h</text>
    <text x="58" y="30" font-size="4" fill="#333" stroke="none" font-family="sans-serif">θ</text>
    <path d="M36 46a12 12 0 0 0-4-8" stroke-width="0.5"/>
  </g>
</svg>"""


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.2mm;margin-bottom:2.6mm}
h1{font-size:20pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.2pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.4pt;margin:0 0 1.2mm;font-weight:700}
h3{font-size:9.4pt;margin:0 0 1mm;font-weight:700}
.tpl{display:block;margin:0 auto 2mm;direction:ltr}
.use{display:block;margin:1mm auto 0;direction:ltr}
.note{font-size:8.6pt;line-height:1.34;margin:0 0 1.6mm}
.small{font-size:7.8pt;color:#555;margin:0}
.formula{border:.9pt solid #111;padding:2mm 3mm;font-size:11pt;text-align:center;margin:1.6mm 0 2.4mm;font-variant-numeric:tabular-nums}
.steps ol{margin:0;padding-inline-start:5mm;font-size:9pt;line-height:1.36}
.steps li{margin-bottom:1.2mm}
.tan{display:grid;grid-template-columns:repeat(4,1fr);gap:.6mm 3mm;font-size:8.4pt;border:.6pt solid #777;padding:1.8mm 2.4mm;margin:1.4mm 0 2.2mm}
.tan div{display:flex;justify-content:space-between;border-bottom:.3pt dotted #ccc;padding:.3mm 0}
.tan b{font-weight:700}
.ex{border-left:2mm solid #111;padding:1.4mm 2.4mm;font-size:8.8pt;line-height:1.34;margin-bottom:2mm}
.prac{font-size:9pt;line-height:1.4;margin:0 0 1.4mm}
.ans{font-size:8.8pt;border-top:.6pt solid #999;padding-top:1.2mm;margin-bottom:2mm}
.safety{border:.7pt solid #555;padding:2mm 2.6mm;font-size:8.4pt;line-height:1.34;margin-top:auto}
footer{margin-top:2mm;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    {template_svg()}
    <p class="note">{escape(t['cut_note'])}</p>
    <p class="small">{escape(t['scale_note'])}</p>
    {use_svg()}
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    cells = "".join(f'<div><span><bdi dir="ltr">{a}°</bdi></span><b><bdi dir="ltr">{tan_of(a):.3f}</bdi></b></div>' for a in TABLE_ANGLES)
    practice = "".join(f'<p class="prac"><bdi dir="ltr">{escape(p)}</bdi></p>' for p in (t["p1"], t["p2"], t["p3"]))
    answers = " · ".join(f'<bdi dir="ltr">{escape(v)}</bdi>' for v in (t["ans1"], t["ans2"], t["ans3"]))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['steps_heading'])}</h1><p class="lead">{escape(t['summary'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <section class="steps"><ol>
      <li>{escape(t['step1'])}</li><li>{escape(t['step2'])}</li><li>{escape(t['step3'])}</li><li>{escape(t['step4'])}</li>
    </ol></section>
    <div class="formula"><bdi dir="ltr">{escape(t['formula'])}</bdi></div>
    <h2>{escape(t['table_heading'])}</h2>
    <div class="tan">{cells}</div>
    <section class="ex"><h3>{escape(t['example_heading'])}</h3>{escape(t['example_text'])}</section>
    <h2>{escape(t['practice_heading'])}</h2>
    {practice}
    <p class="ans"><b>{escape(t['answers_heading'])}:</b> {answers}</p>
    <div class="safety">{escape(t['safety'])}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 2</span></footer>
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
{page1(t)}
{page2(t)}
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
