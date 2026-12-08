#!/usr/bin/env python3
"""Render a two-page four-quadrant coordinate mystery picture in seven locales.

The picture is stored as ordered parts, so the same data drives the worksheet,
the answer key and the geometry checks below. Everything is original CC0 work.
"""
import json
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

# name, closed?, points (the closing point is implied, never repeated)
PARTS = [
    ("A", True, [(-8, -2), (8, -2), (6, -4), (-6, -4)]),          # hull
    ("B", True, [(-3, -2), (-1, -2), (-1, 0), (-3, 0)]),          # deck cabin
    ("C", False, [(0, -2), (0, 8)]),                              # mast
    ("D", True, [(0.5, 7), (6, 1), (0.5, 1)]),                    # starboard sail
    ("E", True, [(-0.5, 7), (-6, 1), (-0.5, 1)]),                 # port sail
    ("F", False, [(-9, -5), (-7, -6), (-5, -5), (-3, -6), (-1, -5), (1, -6),
                  (3, -5), (5, -6), (7, -5), (9, -6)]),           # waves
    ("G", False, [(-8, 6), (-7, 5), (-6, 6)]),                    # bird
]
EXPECTED_POINTS = 29
EXPECTED_AREAS = {"A": 28.0, "B": 4.0, "D": 16.5, "E": 16.5}
QUADRANTS = {1: 3, 2: 6, 3: 9, 4: 7}
AXIS_POINTS = 4


# ---------------------------------------------------------------- geometry
def edge_list(points, closed):
    ring = points + [points[0]] if closed else points
    return list(zip(ring, ring[1:]))


def area(points):
    ring = points
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:] + ring[:1]))) / 2


def orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_segment(a, b, p):
    if abs(orient(a, b, p)) > 1e-9:
        return False
    return (min(a[0], b[0]) - 1e-9 <= p[0] <= max(a[0], b[0]) + 1e-9
            and min(a[1], b[1]) - 1e-9 <= p[1] <= max(a[1], b[1]) + 1e-9)


def proper_cross(a, b, c, d):
    o1, o2 = orient(a, b, c), orient(a, b, d)
    o3, o4 = orient(c, d, a), orient(c, d, b)
    return o1 * o2 < 0 and o3 * o4 < 0


def verify():
    """Assert the picture is plottable, simple, closed where promised and measurable."""
    all_points = [p for _, _, pts in PARTS for p in pts]
    assert len(all_points) == EXPECTED_POINTS, len(all_points)
    assert all(-9 <= x <= 9 and -9 <= y <= 9 for x, y in all_points)
    assert all(x * 2 == int(x * 2) and y * 2 == int(y * 2) for x, y in all_points)
    for name, closed, pts in PARTS:
        assert len(set(pts)) == len(pts), f"part {name} repeats a point"
        assert len(pts) >= 2
        if closed:
            assert len(pts) >= 3
        # every part is a simple polyline: no proper crossing and no touching
        segs = edge_list(pts, closed)
        for i, (a, b) in enumerate(segs):
            for j in range(i + 1, len(segs)):
                if j == i + 1 or (closed and i == 0 and j == len(segs) - 1):
                    continue
                c, d = segs[j]
                assert not proper_cross(a, b, c, d), f"part {name} crosses itself"
                for p in (a, b):
                    assert not on_segment(c, d, p), f"part {name} touches itself"
    # different parts may meet at a point but must not cross through each other
    for i, (na, ca, pa) in enumerate(PARTS):
        for nb, cb, pb in PARTS[i + 1:]:
            for a, b in edge_list(pa, ca):
                for c, d in edge_list(pb, cb):
                    assert not proper_cross(a, b, c, d), f"parts {na} and {nb} cross"
    # measured areas are the ones printed in the checks
    for name, expected in EXPECTED_AREAS.items():
        pts = next(p for n, _, p in PARTS if n == name)
        assert abs(area(pts) - expected) < 1e-9, (name, area(pts))
    # the two sails are exact mirror images, so the picture reads as a boat
    left = next(p for n, _, p in PARTS if n == "E")
    right = [(-x, y) for x, y in next(p for n, _, p in PARTS if n == "D")]
    assert left == right, (left, right)
    # every quadrant is exercised, and only the mast and one wave touch an axis
    counts = {1: 0, 2: 0, 3: 0, 4: 0}
    axis = 0
    for x, y in all_points:
        if x == 0 or y == 0:
            axis += 1
        elif x > 0 and y > 0:
            counts[1] += 1
        elif x < 0 and y > 0:
            counts[2] += 1
        elif x < 0 and y < 0:
            counts[3] += 1
        else:
            counts[4] += 1
    assert counts == QUADRANTS, counts
    assert axis == AXIS_POINTS, axis
    # the mast stands on the deck, rises above both sails, and the waves stay low
    mast = next(p for n, _, p in PARTS if n == "C")
    hull = next(p for n, _, p in PARTS if n == "A")
    assert on_segment(hull[0], hull[1], mast[0])
    assert mast[1][1] > max(y for x, y in next(p for n, _, p in PARTS if n == "D"))
    assert max(y for x, y in next(p for n, _, p in PARTS if n == "F")) < min(y for x, y in hull)
    return {"points": len(all_points), "quadrants": counts, "axis": axis,
            "areas": {k: area(next(p for n, _, p in PARTS if n == k)) for k in EXPECTED_AREAS}}


# ---------------------------------------------------------------- helpers
def number(value):
    text = f"{value:g}"
    return text.replace("-", "\u2212")


def pair(point):
    return f"({number(point[0])}, {number(point[1])})"


COORD = re.compile(r"\([\u2212-]?\d+(?:\.\d+)?, ?[\u2212-]?\d+(?:\.\d+)?\)")


def isolate(text):
    """Keep coordinate pairs and x = 0 left-to-right inside Arabic sentences."""
    text = COORD.sub(lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', text)
    return re.sub(r"(?<![\w>])x = 0(?![\w<])", '<bdi dir="ltr">x = 0</bdi>', text)


def plane_svg(width_mm, lo=-10, hi=10, with_picture=False, quadrants=True, tick_labels=True):
    pad = 7.0
    span = hi - lo
    scale = width_mm / span
    total = width_mm + 2 * pad

    def sx(x):
        return pad + (x - lo) * scale

    def sy(y):
        return pad + (hi - y) * scale

    out = [f'<svg class="plane" viewBox="0 0 {total:.2f} {total:.2f}" role="img">']
    for i in range(lo, hi + 1):
        if i == 0:
            continue
        col = "#e4e4e4" if i % 5 else "#c9c9c9"
        wide = 0.18 if i % 5 else 0.28
        out.append(f'<line x1="{sx(i):.2f}" y1="{sy(hi):.2f}" x2="{sx(i):.2f}" y2="{sy(lo):.2f}" stroke="{col}" stroke-width="{wide}"/>')
        out.append(f'<line x1="{sx(lo):.2f}" y1="{sy(i):.2f}" x2="{sx(hi):.2f}" y2="{sy(i):.2f}" stroke="{col}" stroke-width="{wide}"/>')
    if lo <= 0 <= hi:
        out.append(f'<line x1="{sx(lo):.2f}" y1="{sy(0):.2f}" x2="{sx(hi):.2f}" y2="{sy(0):.2f}" stroke="#111" stroke-width="0.55"/>')
        out.append(f'<line x1="{sx(0):.2f}" y1="{sy(lo):.2f}" x2="{sx(0):.2f}" y2="{sy(hi):.2f}" stroke="#111" stroke-width="0.55"/>')
        for i in range(lo + 1, hi):
            out.append(f'<line x1="{sx(i):.2f}" y1="{sy(0) - 0.8:.2f}" x2="{sx(i):.2f}" y2="{sy(0) + 0.8:.2f}" stroke="#111" stroke-width="0.35"/>')
            out.append(f'<line x1="{sx(0) - 0.8:.2f}" y1="{sy(i):.2f}" x2="{sx(0) + 0.8:.2f}" y2="{sy(i):.2f}" stroke="#111" stroke-width="0.35"/>')
        if tick_labels:
            start = -((hi // 2) * 2)
            for i in range(start, hi + 1, 2):
                if i == 0:
                    continue
                out.append(f'<text x="{sx(i):.2f}" y="{sy(0) + 4.3:.2f}" text-anchor="middle" font-size="2.7" fill="#333">{number(i)}</text>')
                out.append(f'<text x="{sx(0) - 1.7:.2f}" y="{sy(i) + 0.9:.2f}" text-anchor="end" font-size="2.7" fill="#333">{number(i)}</text>')
        out.append(f'<text x="{sx(hi) - 1.2:.2f}" y="{sy(0) - 2.0:.2f}" text-anchor="end" font-size="3.1" font-style="italic" fill="#111">x</text>')
        out.append(f'<text x="{sx(0) + 2.0:.2f}" y="{sy(hi) + 2.2:.2f}" font-size="3.1" font-style="italic" fill="#111">y</text>')
        if quadrants:
            for label, x, y in (("I", 6, 6), ("II", -6, 6), ("III", -6, -6), ("IV", 6, -6)):
                out.append(f'<text x="{sx(x):.2f}" y="{sy(y) + 1.2:.2f}" text-anchor="middle" font-size="3.6" fill="#b9b9b9" font-weight="600">{label}</text>')
    if with_picture:
        for name, closed, pts in PARTS:
            d = " ".join(f"{'M' if k == 0 else 'L'}{sx(x):.2f} {sy(y):.2f}" for k, (x, y) in enumerate(pts))
            if closed:
                d += " Z"
            out.append(f'<path d="{d}" fill="none" stroke="#111" stroke-width="0.85" stroke-linejoin="round" stroke-linecap="round"/>')
        for x, y in [p for _, _, pts in PARTS for p in pts]:
            out.append(f'<circle cx="{sx(x):.2f}" cy="{sy(y):.2f}" r="0.72" fill="#111"/>')
    out.append("</svg>")
    return "".join(out)


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1c1c1c;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif;-webkit-print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.4mm;margin-bottom:3.2mm}
h1{font-size:21pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.8pt;margin:1.1mm 0 0}
.meta{font-size:7.9pt;color:#555;margin:.9mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.9pt;font-weight:700;letter-spacing:.07em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.6pt;margin:0 0 1.6mm;font-weight:700}
.how{border:0.7pt solid #555;border-inline-start:2.2mm solid #111;padding:2.3mm 3mm;margin:0 0 3mm;font-size:9.2pt;line-height:1.42}
figure{margin:0;text-align:center}
.plane{display:block;direction:ltr;margin:0 auto}
.gridwrap{text-align:center;margin:0 0 1.8mm}
.gridwrap .plane{width:150mm;height:150mm}
.parts{font-size:9.4pt}
.pts{width:100%;border-collapse:collapse;direction:ltr;text-align:left;font-variant-numeric:tabular-nums}
.pts th{width:11mm;text-align:left;font-weight:700;padding:.62mm 0;white-space:nowrap;vertical-align:top}
.pts td{padding:.62mm 0 .62mm 1.6mm;border-bottom:.4pt dotted #b8b8b8;line-height:1.28}
.pts tr:last-child td{border-bottom:none}
.legend{font-size:8.1pt;color:#444;margin:1mm 0 0}
.tally{margin:2.2mm 0 0;display:flex;align-items:flex-end;gap:5mm}
.tally .note{flex:1;font-size:7.9pt;line-height:1.3}
.tally-t{border-collapse:collapse;direction:ltr;flex:none}
.tally-t th{width:12.5mm;font-size:7.4pt;font-weight:700;text-align:center;padding:0 0 .7mm}
.tally-t td{height:7.6mm;border:.6pt solid #8a8a8a}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.3mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
.answerfig{width:140mm;margin:0 auto}
.answerfig .plane{width:140mm;height:140mm}
.checks{margin:2.4mm 0 0}
.checks h2{margin-bottom:1.4mm}
.checks ol{display:grid;grid-template-columns:repeat(3,1fr);gap:4.5mm;margin:0;padding:0;list-style:none}
.checks li{font-size:8.3pt;line-height:1.3;min-width:0}
.checks .q{font-weight:700;margin:0}
.checks .a{margin:.6mm 0 0;color:#222}
.checks bdi{white-space:nowrap}
.tip{border:0.7pt dashed #555;padding:1.5mm 2.4mm;margin:2.4mm 0 0;font-size:7.9pt;line-height:1.3}
.own{border:0.7pt dashed #555;padding:2.4mm 3mm;display:flex;gap:6mm;align-items:center;margin-top:5mm;text-align:start}
.own .txt{flex:1;font-size:8.7pt;line-height:1.34}
.own h2{margin-bottom:1mm}
.own .plane{width:52mm;height:52mm}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
html[dir=rtl] .pts{direction:rtl}
html[dir=rtl] .pts th{text-align:right;padding-inline:0 1.8mm}
html[dir=rtl] .pts td{direction:ltr;text-align:right;padding:.62mm 0}
"""


def page1(t, lang):
    rows = "".join(
        f'<tr><th>{name}{" ●" if closed else ""}</th><td>'
        + " ".join(f"<bdi>{pair(p)}</bdi>" for p in pts)
        + "</td></tr>"
        for name, closed, pts in PARTS
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <p class="how">{isolate(escape(t['steps']))}</p>
    <div class="gridwrap">{plane_svg(150)}</div>
    <div class="parts"><h2>{escape(t['points_heading'])}</h2>
      <table class="pts">{rows}</table>
      <p class="legend">{escape(t['closed_legend'])}</p>
    </div>
    <div class="tally"><div class="note"><b>{escape(t['tally_heading'])}.</b> {escape(t['tally_note'])}</div>
      <table class="tally-t"><tr><th>I</th><th>II</th><th>III</th><th>IV</th><th>{escape(t['axis_label'])}</th></tr><tr><td></td><td></td><td></td><td></td><td></td></tr></table>
    </div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span class="pg" dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t, lang):
    checks = "".join(
        f'<li><p class="q"><b>{i}.</b> {escape(t["q" + str(i)])}</p><p class="a">{isolate(escape(t["a" + str(i)]))}'
        + (f' <bdi dir="ltr">{escape(t["a3m"])}</bdi>' if i == 3 else "")
        + "</p></li>"
        for i in (1, 2, 3)
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['answer_title'])}</h1><p class="lead">{escape(t['answer_sub'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <figure class="answerfig">{plane_svg(140, with_picture=True)}</figure>
    <section class="checks"><h2>{escape(t['check_heading'])}</h2><ol>{checks}</ol></section>
    <p class="tip"><b>{escape(t['tip_heading'])}.</b> {isolate(escape(t['tip']))}</p>
    <figure class="own"><div class="txt"><h2>{escape(t['own_heading'])}</h2><p>{isolate(escape(t['own']))}</p></div>{plane_svg(52, 0, 6, quadrants=False)}</figure>
    <footer><span>AwesomeA4 · CC0 1.0</span><span class="pg" dir="ltr">2 / 2</span></footer>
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
{page1(t, lang)}
{page2(t, lang)}
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
