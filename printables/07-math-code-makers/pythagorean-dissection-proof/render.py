#!/usr/bin/env python3
"""Render the two-page cut-and-move proof of the Pythagorean theorem."""
from html import escape as e
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#111}
.page{width:210mm;height:297mm;padding:13mm 14mm 12mm;position:relative;overflow:hidden;page-break-after:always;
  font-family:'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif;font-size:10.5pt;line-height:1.4}
.page:last-child{page-break-after:auto}
h1{font-weight:600;font-size:21pt;line-height:1.16;margin:0 0 2.5mm}
h2{font-weight:600;font-size:13.5pt;margin:0 0 2mm}
p{margin:0 0 2mm}
.lead{font-size:12pt}
.meta{font-size:9.5pt;color:#333}
.frames{display:flex;gap:14mm;justify-content:center;align-items:flex-start;margin:5mm 0 2mm}
.frame{text-align:center}
.frame h3{font-weight:600;font-size:11pt;margin:0 0 1.5mm}
.frame svg{display:block}
.note{font-size:9.5pt;color:#333;text-align:center;margin:1.5mm 0 0}
.pieces{display:grid;grid-template-columns:repeat(2,40mm);gap:8mm 14mm;justify-content:center;margin:3mm 0 1mm}
.pieces svg{display:block}
.check{display:flex;align-items:center;gap:3mm;margin:4mm 0 1mm;font-size:9pt}
.steps{padding-inline-start:6mm;margin:2mm 0 4mm}
.steps li{margin-bottom:1.6mm;padding-inline-start:1mm}
.algebra{border:.3mm solid #666;border-radius:1.5mm;padding:2.5mm 3mm;margin:0 0 3mm;font-size:10pt}
.practice{display:grid;grid-template-columns:1fr 1fr;gap:2mm 8mm;margin:2mm 0 3mm}
.practice p{margin:0;border-bottom:.2mm solid #999;padding-bottom:2.2mm}
.answers{font-size:9.5pt;color:#333}
.drawbox{border:.3mm dashed #666;border-radius:2mm;padding:3mm 3.5mm;margin-top:2mm}
.drawrow{display:flex;align-items:center;gap:6mm}
.drawrow p{margin:0;flex:1}
.drawspace{height:52mm;margin-top:3mm;border:.2mm solid #ccc;
  background-image:repeating-linear-gradient(0deg,#e4e4e4 0 0.2mm,transparent 0.2mm 5mm),
                   repeating-linear-gradient(90deg,#e4e4e4 0 0.2mm,transparent 0.2mm 5mm)}
.foot{position:absolute;bottom:8mm;inset-inline:14mm;border-top:.25mm solid #999;padding-top:1.5mm;
  display:flex;justify-content:space-between;font-size:8pt;color:#333}
html[lang=ar] .page{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
html[lang=ar] h1,html[lang=ar] h2,html[lang=ar] h3{font-weight:500}
html[lang=zh] h1,html[lang=zh] h2,html[lang=zh] h3{font-weight:500}
"""

FRAME = """
<svg xmlns="http://www.w3.org/2000/svg" width="70mm" height="70mm" viewBox="0 0 70 70" role="img" aria-label="7 cm square layout">
<rect x="0.4" y="0.4" width="69.2" height="69.2" fill="none" stroke="#111" stroke-width="0.6"/>
{dashes}
{labels}
</svg>
"""


def dash_triangle(points):
    path = "M" + "L".join(f"{x:.3f} {y:.3f}" for x, y in points) + "Z"
    return f'<path d="{path}" fill="none" stroke="#777" stroke-width="0.35" stroke-dasharray="2.2 1.4"/>'


def dash_square(x, y, w, h):
    return (f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="none" '
            f'stroke="#777" stroke-width="0.35" stroke-dasharray="2.2 1.4"/>')


def label(x, y, text, size=3.6):
    return (f'<text x="{x:.3f}" y="{y:.3f}" font-size="{size}" text-anchor="middle" '
            f'dominant-baseline="central" fill="#222">{text}</text>')


def frame_a():
    dashes = "".join([
        dash_triangle([(0, 0), (30, 0), (0, 40)]),
        dash_triangle([(70, 0), (70, 30), (30, 0)]),
        dash_triangle([(70, 70), (40, 70), (70, 30)]),
        dash_triangle([(0, 70), (0, 40), (40, 70)]),
        dash_triangle([(30, 0), (70, 30), (40, 70), (0, 40)]),
    ])
    labels = label(35, 35, "c²")
    return FRAME.format(dashes=dashes, labels=labels)


def frame_b():
    dashes = "".join([
        dash_square(0, 40, 30, 30),
        dash_square(30, 0, 40, 40),
        dash_triangle([(0, 0), (30, 0), (30, 40)]),
        dash_triangle([(0, 0), (0, 40), (30, 40)]),
        dash_triangle([(30, 40), (70, 40), (70, 70)]),
        dash_triangle([(30, 40), (30, 70), (70, 70)]),
    ])
    labels = label(15, 55, "a²") + label(50, 20, "b²")
    return FRAME.format(dashes=dashes, labels=labels)


def piece():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="40mm" height="30mm" viewBox="0 0 40 30" '
            'role="img" aria-label="3-4-5 triangle to cut out">'
            '<path d="M0.3 29.7L0.3 0.3L39.7 0.3Z" fill="none" stroke="#111" stroke-width="0.55" '
            'stroke-linejoin="round"/></svg>')


def triangle_diagram():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="38mm" height="30mm" viewBox="0 0 38 30" '
            'role="img" aria-label="right triangle">'
            '<path d="M4 26L4 4L34 26Z" fill="none" stroke="#222" stroke-width="0.5" stroke-linejoin="round"/>'
            '<text x="2" y="16" font-size="3.4" text-anchor="end" fill="#222">a</text>'
            '<text x="18" y="28.5" font-size="3.4" text-anchor="middle" fill="#222">b</text>'
            '<text x="23" y="13" font-size="3.4" text-anchor="middle" fill="#222">c</text></svg>')


def check_square():
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="10mm" height="10mm" viewBox="0 0 10 10" '
            'role="img" aria-label="1 cm check square"><rect x="0.3" y="0.3" width="9.4" height="9.4" '
            'fill="none" stroke="#111" stroke-width="0.4"/></svg>')


def page(inner, t, number):
    return (f'<section class="page">{inner}'
            f'<footer class="foot"><span>{e(t["credit"])}</span><span dir="ltr">{number} / 2</span></footer>'
            f'</section>')


def fmt(s):
    return re.sub(r"\{\{(.+?)\}\}", lambda m: f'<bdi dir="ltr">{m.group(1)}</bdi>', e(s))


def render(t, lang):
    rtl = lang == "ar"
    p1 = (
        f'<h1>{e(t["title"])}</h1><p class="lead">{fmt(t["summary"])}</p>'
        f'<p class="meta">{e(t["instructions"])}</p><p class="meta">{e(t["materials"])}</p>'
        '<div class="frames">'
        f'<div class="frame"><h3>{e(t["square_a"])}</h3>{frame_a()}</div>'
        f'<div class="frame"><h3>{e(t["square_b"])}</h3>{frame_b()}</div>'
        '</div>'
        f'<p class="note">{e(t["frame_note"])}</p>'
        f'<h2 style="margin-top:5mm">{e(t["cut_title"])}</h2>'
        f'<div class="pieces">{piece()}{piece()}{piece()}{piece()}</div>'
        f'<div class="check">{check_square()}<span>{e(t["one_cm"])}</span></div>'
    )
    p2 = (
        f'<h2>{e(t["step_title"])}</h2>'
        f'<ol class="steps"><li>{e(t["step1"])}</li><li>{e(t["step2"])}</li>'
        f'<li>{e(t["step3"])}</li><li>{fmt(t["step4"])}</li></ol>'
        f'<h2>{e(t["algebra_title"])}</h2><div class="algebra">{fmt(t["algebra"])}</div>'
        f'<p>{fmt(t["check"])}</p>'
        f'<h2>{e(t["practice_title"])}</h2><p class="meta">{fmt(t["practice_intro"])}</p>'
        f'<div class="practice"><p>{fmt(t["q1"])}</p><p>{fmt(t["q2"])}</p>'
        f'<p>{fmt(t["q3"])}</p><p>{fmt(t["q4"])}</p></div>'
        f'<p class="answers"><b>{e(t["answers_title"])}:</b> {e(t["answers"])}</p>'
        f'<h2 style="margin-top:4mm">{e(t["extension_title"])}</h2><p>{fmt(t["extension"])}</p>'
        f'<h2 style="margin-top:5mm">{e(t["draw_title"])}</h2>'
        f'<div class="drawbox"><div class="drawrow"><p class="meta">{fmt(t["draw_prompt"])}</p>'
        f'{triangle_diagram()}</div><div class="drawspace"></div></div>'
    )
    html = (f'<!doctype html><html lang="{lang}" dir="{"rtl" if rtl else "ltr"}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t["title"])}</title>'
            f'<style>{CSS}</style></head><body>'
            + page(p1, t, 1) + page(p2, t, 2) + '</body></html>')
    out = ROOT / "editions" / lang
    out.mkdir(parents=True, exist_ok=True)
    (out / "source.html").write_text(html, encoding="utf-8")





def _area(poly):
    s = 0.0
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        s += x1 * y2 - x2 * y1
    return abs(s) / 2.0


def _dist(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5


def verify():
    tri = [(0, 0), (30, 0), (0, 40)]
    sides = sorted([_dist(tri[0], tri[1]), _dist(tri[1], tri[2]), _dist(tri[2], tri[0])])
    assert [round(s, 6) for s in sides] == [30.0, 40.0, 50.0], sides
    assert abs(_area(tri) - 600.0) < 1e-9
    assert _dist((0, 0), (70, 0)) == 70.0
    triangle_area = 4 * _area(tri)
    assert abs(triangle_area + 50.0 ** 2 - 70.0 ** 2) < 1e-9
    assert abs(triangle_area + 30.0 ** 2 + 40.0 ** 2 - 70.0 ** 2) < 1e-9
    assert abs(30.0 ** 2 + 40.0 ** 2 - 50.0 ** 2) < 1e-9


if __name__ == "__main__":
    verify()
    for f in sorted((ROOT / "translations").glob("*.json")):
        render(json.loads(f.read_text(encoding="utf-8")), f.stem)