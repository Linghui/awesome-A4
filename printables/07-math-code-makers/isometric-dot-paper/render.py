#!/usr/bin/env python3
"""Render an isometric dot-paper pack: dot field, cube guide and four practice boxes.

The lattice and every projected vertex are computed from one set of constants, so
the printed dots, the guide and the answer key cannot drift apart. All original
CC0 work.
"""
import json
import math
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

S = 10.0                      # one dot step = 1 cm
COS30 = math.sqrt(3.0) / 2.0
SIN30 = 0.5
DX = S * COS30                # 8.660 mm
DY = S * SIN30                # 5.000 mm
# screen vectors: u down-right, v down-left, w up; u + v = -w
U = (DX, DY)
V = (-DX, DY)
W = (0.0, -S)
BOXES = [(1, 1, 1), (3, 1, 1), (1, 1, 3), (2, 2, 1)]


# ---------------------------------------------------------------- geometry
def project(origin, x, y, z, s=S):
    dx = s * COS30
    dy = s * SIN30
    return (origin[0] + (x - y) * dx, origin[1] + (x + y) * dy - z * s)


def box_vertices(a, b, c):
    return [(i, j, k) for i in (0, a) for j in (0, b) for k in (0, c)]


def box_edges(a, b, c):
    verts = box_vertices(a, b, c)
    out = []
    for p in verts:
        for q in verts:
            if p < q and sum(1 for x, y in zip(p, q) if x != y) == 1:
                out.append((p, q))
    return out


def hidden_edges(a, b, c):
    return [(p, q) for p, q in box_edges(a, b, c) if p == (0, 0, 0) or q == (0, 0, 0)]


def visible_edges(a, b, c):
    return [e for e in box_edges(a, b, c) if e not in hidden_edges(a, b, c)]


def bbox(a, b, c, s=S):
    pts = [project((0.0, 0.0), *v, s=s) for v in box_vertices(a, b, c)]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return min(xs), max(xs), min(ys), max(ys)


def snap_origin(origin, s=S):
    """Move a wanted origin to the nearest lattice dot (k + m even)."""
    dx = s * COS30
    dy = s * SIN30
    k = round(origin[0] / dx)
    m = round(origin[1] / dy)
    if (k + m) % 2:
        if (k + m + 1) % 2 == 0:
            m += 1
        else:
            k += 1
    return (k * dx, m * dy)


def on_lattice(point, origin, s=S):
    dx = s * COS30
    dy = s * SIN30
    k = round((point[0] - origin[0]) / dx)
    m = round((point[1] - origin[1]) / dy)
    ok = abs(point[0] - origin[0] - k * dx) < 1e-9 and abs(point[1] - origin[1] - m * dy) < 1e-9
    return ok and (k + m) % 2 == 0


def verify():
    assert abs(math.dist((0, 0), U) - S) < 1e-9
    assert abs(math.dist((0, 0), V) - S) < 1e-9
    assert abs(math.dist((0, 0), W) - S) < 1e-9
    assert abs(U[0] * V[0] + U[1] * V[1] + S * S / 2) < 1e-9
    assert abs((U[0] + V[0] + W[0], U[1] + V[1] + W[1])[1]) < 1e-9
    for a, b, c in BOXES:
        edges = box_edges(a, b, c)
        assert len(edges) == 12, (a, b, c, len(edges))
        assert len(hidden_edges(a, b, c)) == 3
        for p, q in edges:
            expected = S * sum(abs(x - y) for x, y in zip(p, q))
            got = math.dist(project((0.0, 0.0), *p), project((0.0, 0.0), *q))
            assert abs(got - expected) < 1e-9, (a, b, c, p, q, got, expected)
            # every end sits exactly on a lattice dot
            assert on_lattice(project((0.0, 0.0), *p), (0.0, 0.0)), (a, b, c, p)
        if (a, b, c) == (1, 1, 1):
            # the body diagonal lies along the view direction: near and far corners meet
            assert project((0.0, 0.0), a, b, c) == project((0.0, 0.0), 0, 0, 0)
    # the unit cube projects to six rim vertices plus the shared centre
    cube_pts = {project((0.0, 0.0), *v) for v in box_vertices(1, 1, 1)}
    assert len(cube_pts) == 7, len(cube_pts)
    # a cube's body diagonal projects to zero length, so its faces are rhombi
    for p, q in box_edges(1, 1, 1):
        assert abs(math.dist(project((0.0, 0.0), *p), project((0.0, 0.0), *q)) - S) < 1e-9
    # task labels and answer drawings share the same box list
    assert len(BOXES) == 4
    return [{"box": f"{a}x{b}x{c}", "edges": len(box_edges(a, b, c)),
             "hidden": len(hidden_edges(a, b, c))} for a, b, c in BOXES]


# ---------------------------------------------------------------- drawing
def dots(origin, width, height, s=S, r=0.5, margin=2.0):
    dx = s * COS30
    dy = s * SIN30
    out = []
    kmax = int(width / dx) + 3
    mmax = int(height / dy) + 3
    for k in range(-kmax, kmax + 1):
        for m in range(-mmax, mmax + 1):
            if (k + m) % 2:
                continue
            x = origin[0] + k * dx
            y = origin[1] + m * dy
            if margin <= x <= width - margin and margin <= y <= height - margin:
                out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}"/>')
    return out


def panel(width, height, box=None, s=S, show_dots=True, r=0.5, pad=2.0, hidden=True):
    """A dot panel with an optional box centred in it."""
    origin = (0.0, 0.0)
    if box:
        minx, maxx, miny, maxy = bbox(*box, s=s)
        want = (width / 2 - (minx + maxx) / 2, height / 2 - (miny + maxy) / 2)
        origin = snap_origin(want, s=s)
    out = [f'<svg class="iso" viewBox="0 0 {width:.1f} {height:.1f}" direction="ltr">']
    if show_dots:
        out.append(f'<g fill="#555">{"".join(dots(origin, width, height, s=s, r=r, margin=pad))}</g>')
    if box:
        a, b, c = box
        solid = visible_edges(a, b, c)
        for p, q in solid:
            x1, y1 = project(origin, *p, s=s)
            x2, y2 = project(origin, *q, s=s)
            out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#111" stroke-width="{max(0.8, s * 0.085):.2f}" stroke-linecap="round"/>')
        if hidden:
            for p, q in hidden_edges(a, b, c):
                x1, y1 = project(origin, *p, s=s)
                x2, y2 = project(origin, *q, s=s)
                out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#111" stroke-width="{max(0.6, s * 0.06):.2f}" stroke-dasharray="2.2 1.6" stroke-linecap="round"/>')
    out.append("</svg>")
    return "".join(out)


def axes_figure(s=12.0, width=66.0, height=52.0):
    origin = snap_origin((width * 0.46, height * 0.55), s=s)
    dx = s * COS30
    dy = s * SIN30
    out = [f'<svg class="iso" viewBox="0 0 {width:.1f} {height:.1f}" direction="ltr">']
    out.append(f'<g fill="#555">{"".join(dots(origin, width, height, s=s, r=0.55))}</g>')
    # the three visible edges from the nearest corner: down, up-right, up-left
    ends = [(origin[0], origin[1] + s), (origin[0] + dx, origin[1] - dy), (origin[0] - dx, origin[1] - dy)]
    for ex, ey in ends:
        out.append(f'<line x1="{origin[0]:.2f}" y1="{origin[1]:.2f}" x2="{ex:.2f}" y2="{ey:.2f}" stroke="#111" stroke-width="1.0" stroke-linecap="round"/>')
        ang = math.atan2(ey - origin[1], ex - origin[0])
        for side in (-0.42, 0.42):
            hx = ex - 2.6 * math.cos(ang + side)
            hy = ey - 2.6 * math.sin(ang + side)
            out.append(f'<line x1="{ex:.2f}" y1="{ey:.2f}" x2="{hx:.2f}" y2="{hy:.2f}" stroke="#111" stroke-width="1.0" stroke-linecap="round"/>')
    out.append(f'<circle cx="{origin[0]:.2f}" cy="{origin[1]:.2f}" r="0.9" fill="#111"/>')
    out.append("</svg>")
    return "".join(out)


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
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.07em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.3pt;margin:0 0 1.2mm;font-weight:700}
.iso{display:block;direction:ltr;margin:0 auto}
.field{flex:1;display:flex;align-items:center;justify-content:center}
.field .iso{width:180mm;height:250mm}
.axes{display:flex;gap:6mm;align-items:center;border:0.7pt solid #555;padding:2.4mm 3mm;margin-bottom:3mm}
.axes .txt{flex:1;font-size:8.8pt;line-height:1.34}
.axes .fig{flex:none;width:66mm}
.steps{display:flex;flex-direction:column;gap:2.4mm}
.step{display:flex;gap:5mm;align-items:center;border:0.6pt solid #777;padding:1.8mm 2.6mm}
.step .txt{flex:1;font-size:8.8pt;line-height:1.34}
.step .txt b{font-weight:800}
.step .fig{flex:none;width:56mm}
.step .iso{width:56mm;height:44mm}
.check{border:0.7pt dashed #555;padding:2.2mm 3mm;margin-top:3mm;font-size:8.8pt;line-height:1.34}
.check h2{margin-bottom:1mm}
.tasks{flex:1;display:grid;grid-template-columns:repeat(2,1fr);grid-template-rows:repeat(2,1fr);gap:3mm}
.task{border:.7pt solid #666;padding:2mm;display:flex;flex-direction:column;align-items:center}
.task .lab{font-size:8.7pt;font-weight:700;align-self:stretch;margin-bottom:1mm}
.task .lab b{font-weight:800}
.task .iso{width:82mm;height:80mm}
.answers{margin-top:2.4mm;border-top:1pt solid #111;padding:1.6mm 0 1.2mm}
.answers h2{margin-bottom:1.4mm}
.answerrow{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.answerrow .item{text-align:center}
.answerrow .iso{width:40mm;height:34mm}
.answerrow .n{font-size:8pt;font-weight:700}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag_paper'])}</div></header>
    <div class="field">{panel(180, 250, s=10, r=0.5)}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 3</span></footer>
  </section>"""


def page2(t):
    steps = ""
    for i, key in enumerate(("step1", "step2", "step3"), 1):
        if i == 1:
            fig = step_figure(56, 44, stage=1)
        elif i == 2:
            # visible edges only: draw step 1 then the rim
            fig = step_figure(56, 44, stage=2)
        else:
            fig = step_figure(56, 44, stage=3)
        steps += f'<div class="step"><div class="txt"><b>{i}.</b> {escape(t[key])}</div><div class="fig">{fig}</div></div>'
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['guide_title'])}</h1><p class="lead">{escape(t['guide_summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag_guide'])}</div></header>
    <div class="axes"><div class="txt"><h2>{escape(t['axes_heading'])}</h2><p>{escape(t['axes_text'])}</p></div><div class="fig">{axes_figure()}</div></div>
    <div class="steps">{steps}</div>
    <div class="check"><h2>{escape(t['check_heading'])}</h2><p>{escape(t['check_text'])}</p></div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 3</span></footer>
  </section>"""


def step_figure(width, height, stage):
    """Cube diagram: stage 1 = three near edges, 2 = plus rim, 3 = plus hidden."""
    a = b = c = 1
    s = 12.0
    minx, maxx, miny, maxy = bbox(a, b, c, s=s)
    origin = snap_origin((width / 2 - (minx + maxx) / 2, height / 2 - (miny + maxy) / 2), s=s)
    near = (a, b, c)
    near_edges = [(p, q) for p, q in box_edges(a, b, c) if near in (p, q)]
    rims = [(p, q) for p, q in visible_edges(a, b, c) if (p, q) not in near_edges and (q, p) not in near_edges]
    out = [f'<svg class="iso" viewBox="0 0 {width:.1f} {height:.1f}" direction="ltr">']
    out.append(f'<g fill="#555">{"".join(dots(origin, width, height, s=s, r=0.5))}</g>')
    lines = [(e, "solid") for e in near_edges]
    if stage >= 2:
        lines += [(e, "solid") for e in rims]
    if stage >= 3:
        lines += [(e, "dashed") for e in hidden_edges(a, b, c)]
    for (p, q), style in lines:
        x1, y1 = project(origin, *p, s=s)
        x2, y2 = project(origin, *q, s=s)
        if style == "dashed":
            out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#111" stroke-width="0.8" stroke-dasharray="2.2 1.6" stroke-linecap="round"/>')
        else:
            out.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#111" stroke-width="1.0" stroke-linecap="round"/>')
    out.append("</svg>")
    return "".join(out)


def page3(t):
    labels = (t["t1"], t["t2"], t["t3"], t["t4"])
    tasks = ""
    for i, (box, label) in enumerate(zip(BOXES, labels), 1):
        tasks += f'<div class="task"><div class="lab"><b>{i}.</b> {escape(label)}</div>{panel(82, 80, box=None, s=10, r=0.55)}</div>'
    answers = "".join(
        f'<div class="item"><div class="n">{i}</div>{panel(40, 34, box=box, s=7, r=0.4)}</div>'
        for i, box in enumerate(BOXES, 1)
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['tasks_title'])}</h1><p class="lead">{escape(t['tasks_summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag_tasks'])}</div></header>
    <div class="tasks">{tasks}</div>
    <section class="answers"><h2>{escape(t['answers_heading'])}</h2><div class="answerrow">{answers}</div></section>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">3 / 3</span></footer>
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
{page3(t)}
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
