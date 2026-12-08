#!/usr/bin/env python3
"""Render a 1 cm dot-paper sheet and twelve Pick's-theorem task cards.

The shapes are lattice polygons stored once; the same data draws the cards,
computes the printed answers and runs the geometry checks on every build.
All artwork and text are original CC0 material.
"""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

# name, vertices (counter-clockwise, no repeated closing point), on a 4 x 4 dot grid
SHAPES = [
    ("rect-2x4", [(0, 0), (4, 0), (4, 2), (0, 2)]),
    ("rect-3x3", [(0, 0), (3, 0), (3, 3), (0, 3)]),
    ("ell", [(0, 0), (3, 0), (3, 1), (1, 1), (1, 3), (0, 3)]),
    ("tee", [(0, 2), (1, 2), (1, 0), (2, 0), (2, 2), (3, 2), (3, 3), (0, 3)]),
    ("long-tee", [(0, 0), (4, 0), (4, 1), (3, 1), (3, 2), (1, 2), (1, 1), (0, 1)]),
    ("c-notch", [(0, 0), (3, 0), (3, 3), (0, 3), (0, 2), (2, 2), (2, 1), (0, 1)]),
    ("zee", [(0, 0), (3, 0), (3, 1), (1, 1), (1, 2), (3, 2), (3, 3), (0, 3)]),
    ("eee", [(0, 0), (3, 0), (3, 1), (1, 1), (1, 2), (2, 2), (2, 3), (0, 3)]),
    ("you", [(0, 0), (4, 0), (4, 3), (3, 3), (3, 1), (1, 1), (1, 3), (0, 3)]),
    ("steps", [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2), (3, 3), (4, 3), (4, 4), (0, 4)]),
    ("boot", [(0, 0), (4, 0), (4, 3), (3, 3), (3, 2), (0, 2)]),
    ("triangle-345", [(0, 0), (4, 0), (4, 3)]),
]
EXPECTED_ANSWERS = [(8, 12), (9, 12), (5, 12), (5, 12), (6, 12), (7, 16), (7, 16), (6, 14), (8, 18), (10, 16), (9, 14), (6, 12)]
GRID_UNITS = 4
CM = 10.0  # millimetres per dot, exactly 1 cm at 100 % print size


# ---------------------------------------------------------------- geometry
def area(poly):
    ring = poly
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))) / 2


def perimeter(poly):
    total = 0.0
    for a, b in zip(poly, poly[1:] + poly[:1]):
        total += ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5
    return total


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_segment(a, b, p):
    if abs(orient(a, b, p)) > 1e-9:
        return False
    return (min(a[0], b[0]) - 1e-9 <= p[0] <= max(a[0], b[0]) + 1e-9
            and min(a[1], b[1]) - 1e-9 <= p[1] <= max(a[1], b[1]) + 1e-9)


def proper_cross(a, b, c, d):
    return orient(a, b, c) * orient(a, b, d) < 0 and orient(c, d, a) * orient(c, d, b) < 0


def inside(poly, point):
    x, y = point
    hit = False
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if (a[1] > y) != (b[1] > y):
            crossing = a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if crossing > x:
                hit = not hit
    return hit


def pick_counts(poly):
    xs = range(min(x for x, y in poly), max(x for x, y in poly) + 1)
    ys = range(min(y for x, y in poly), max(y for x, y in poly) + 1)
    interior = boundary = 0
    for x in xs:
        for y in ys:
            if any(on_segment(a, b, (x, y)) for a, b in zip(poly, poly[1:] + poly[:1])):
                boundary += 1
            elif inside(poly, (x, y)):
                interior += 1
    return interior, boundary


def normalized(poly):
    dx = min(x for x, y in poly)
    dy = min(y for x, y in poly)
    return tuple(sorted((x - dx, y - dy) for x, y in poly))


def verify():
    assert len(SHAPES) == len(EXPECTED_ANSWERS) == 12
    answers = []
    for (name, poly), (exp_a, exp_p) in zip(SHAPES, EXPECTED_ANSWERS):
        assert len(poly) >= 3 and len(set(poly)) == len(poly), name
        assert all(0 <= x <= GRID_UNITS and 0 <= y <= GRID_UNITS for x, y in poly), name
        # simple polygon: no crossing and no touching between non-adjacent edges
        ring = poly + [poly[0]]
        segs = list(zip(ring, ring[1:]))
        n = len(segs)
        for i, (a, b) in enumerate(segs):
            for j in range(i + 1, n):
                if j == i + 1 or (i == 0 and j == n - 1):
                    continue
                c, d = segs[j]
                assert not proper_cross(a, b, c, d), f"{name} crosses itself"
                for p in (a, b):
                    assert not on_segment(c, d, p), f"{name} touches itself"
        box = max(x for x, y in poly) - min(x for x, y in poly)
        tall = max(y for x, y in poly) - min(y for x, y in poly)
        assert box <= GRID_UNITS and tall <= GRID_UNITS, name
        assert box >= 2 and tall >= 2, f"{name} is too thin to be a useful card"
        a, p = area(poly), perimeter(poly)
        assert abs(a - round(a)) < 1e-9, (name, a)
        assert abs(p - round(p)) < 1e-9, (name, p)
        i, b = pick_counts(poly)
        assert abs(i + b / 2 - 1 - a) < 1e-9, f"{name}: Pick mismatch {i}+{b}/2-1 != {a}"
        assert (round(a), round(p)) == (exp_a, exp_p), (name, a, p, exp_a, exp_p)
        answers.append((round(a), round(p)))
    # all twelve shapes are different even after translation
    assert len({normalized(poly) for _, poly in SHAPES}) == 12
    return [{"name": n, "area": round(a), "perimeter": round(per),
             "interior": pick_counts(poly)[0], "boundary": pick_counts(poly)[1]}
            for n, poly in SHAPES for a, per in [(area(poly), perimeter(poly))]]


# ---------------------------------------------------------------- drawing
def dot_field(cols=18, rows=20):
    margin = 2.0
    width = cols * CM + 2 * margin
    height = rows * CM + 2 * margin
    dots = []
    for j in range(rows + 1):
        y = margin + j * CM
        for i in range(cols + 1):
            dots.append(f'<circle cx="{margin + i * CM:.2f}" cy="{y:.2f}" r="0.5" fill="#3a3a3a"/>')
    return (f'<svg class="dotfield" viewBox="0 0 {width:.2f} {height:.2f}" '
            f'aria-label="dot grid" direction="ltr">{"".join(dots)}</svg>')


def shape_svg(poly):
    margin = 3.0
    total = GRID_UNITS * CM + 2 * margin
    offx = (GRID_UNITS - (max(x for x, y in poly) - min(x for x, y in poly))) // 2 - min(x for x, y in poly)
    offy = (GRID_UNITS - (max(y for x, y in poly) - min(y for x, y in poly))) // 2 - min(y for x, y in poly)

    def sx(x):
        return margin + (x + offx) * CM

    def sy(y):
        return total - margin - (y + offy) * CM

    dots = []
    for j in range(GRID_UNITS + 1):
        for i in range(GRID_UNITS + 1):
            dots.append(f'<circle cx="{margin + i * CM:.2f}" cy="{total - margin - j * CM:.2f}" r="0.42" fill="#8a8a8a"/>')
    path = " ".join(f"{'M' if k == 0 else 'L'}{sx(x):.2f} {sy(y):.2f}" for k, (x, y) in enumerate(poly)) + " Z"
    corners = "".join(f'<circle cx="{sx(x):.2f}" cy="{sy(y):.2f}" r="0.92" fill="#111"/>' for x, y in poly)
    return (f'<svg class="shape" viewBox="0 0 {total:.2f} {total:.2f}" direction="ltr">'
            f'<g>{"".join(dots)}</g><path d="{path}" fill="none" stroke="#111" stroke-width="0.95" '
            f'stroke-linejoin="round" stroke-linecap="round"/><g>{corners}</g></svg>')


def isolate(text):
    """Protect Latin formulas and size expressions from bidi reordering."""
    text = re.sub(r"A = I \+ B ÷ 2 − 1", lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', text)
    text = re.sub(r"\d+ × \d+", lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', text)
    return text


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1c1c1c;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.2mm;margin-bottom:2.6mm}
h1{font-size:20pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.4pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.07em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.4pt;margin:0 0 1.3mm;font-weight:700}
.toolbox{display:grid;grid-template-columns:1.5fr 1fr;gap:6mm;margin:0 0 2.6mm}
.pick p{font-size:8.7pt;line-height:1.34;margin:0 0 1.1mm}
.pick .formula{font-size:9.6pt;font-weight:700;margin:0 0 1.1mm}
.pick .example{font-size:8.5pt;color:#333}
.pick bdi{white-space:nowrap}
.warm ol{margin:0;padding-inline-start:4.6mm}
.warm li{font-size:8.5pt;line-height:1.3;margin-bottom:1.2mm}
.dotwrap{text-align:center;flex:1;display:flex;align-items:center;justify-content:center}
.dotfield{display:block;direction:ltr;width:184mm;height:204mm}
.cards{flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(4,1fr);gap:2.6mm}
.card{border:.8pt solid #666;padding:1.8mm 2mm;display:flex;flex-direction:column;align-items:center;justify-content:space-between;position:relative;direction:ltr}
.card .num{position:absolute;top:1.4mm;left:2mm;font-size:9pt;font-weight:800}
.card .shape{width:39mm;height:39mm;margin-top:3.2mm}
.ask{display:flex;gap:1.8mm;align-items:flex-end;font-size:8.4pt;font-weight:700;justify-content:center;width:100%}
.blank{display:inline-block;width:8.5mm;height:3.1mm;border-bottom:.8pt solid #111}
.legend{font-size:8.2pt;color:#333;margin:1.6mm 0 0}
.answers{margin-top:auto;border-top:.8pt solid #111;padding-top:1.6mm}
.answers h2{margin-bottom:1.2mm}
.answer-grid{display:grid;grid-template-columns:repeat(6,1fr);gap:1mm 2mm;direction:ltr;font-size:7.9pt;text-align:center;font-variant-numeric:tabular-nums}
.answer-grid span{white-space:nowrap}
.answer-grid b{font-weight:800}
footer{margin-top:1.8mm;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
html[dir=rtl] .toolbox{grid-template-columns:1fr 1.5fr}
html[dir=rtl] .card{direction:ltr}
"""


def page1(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag_paper'])}</div></header>
    <section class="toolbox">
      <div class="pick"><h2>{escape(t['pick_heading'])}</h2>
        <p class="formula">{isolate(escape(t['pick_text']))}</p>
        <p class="example"><b>{escape(t['example_heading'])}.</b> {isolate(escape(t['example_text']))} <bdi dir="ltr">6 + 14 ÷ 2 − 1 = 12</bdi> {escape(t['unit_squares'])}.</p>
      </div>
      <div class="warm"><h2>{escape(t['warm_heading'])}</h2><ol><li>{isolate(escape(t['w1']))}</li><li>{isolate(escape(t['w2']))}</li><li>{isolate(escape(t['w3']))}</li></ol></div>
    </section>
    <div class="dotwrap">{dot_field()}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    cards = "".join(
        f'<div class="card"><span class="num">{i}</span>{shape_svg(poly)}'
        f'<span class="ask"><span>A</span><span class="blank"></span><span>P</span><span class="blank"></span></span></div>'
        for i, (_, poly) in enumerate(SHAPES, 1)
    )
    answers = "".join(
        f'<span><b>{i}</b> A{a} P{p}</span>'
        for i, (a, p) in enumerate(EXPECTED_ANSWERS, 1)
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['cards_title'])}</h1><p class="lead">{escape(t['cards_summary'])}</p><p class="meta">{escape(t['hint'])}</p></div><div class="tag">{escape(t['tag_cards'])}</div></header>
    <div class="cards">{cards}</div>
    <p class="legend"><bdi dir="ltr">A</bdi> = {escape(t['area_label'])} · <bdi dir="ltr">P</bdi> = {escape(t['perimeter_label'])}</p>
    <section class="answers"><h2>{escape(t['answers_heading'])}</h2><div class="answer-grid">{answers}</div></section>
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
    for row in render():
        print(row)
