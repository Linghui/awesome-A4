#!/usr/bin/env python3
"""Render a translation-tessellation lab: cut a square into a tile, then tile a grid.

One polyomino drives the diagrams, the template, the proofs and the printed
answers. The cut-and-tape construction is asserted against the finished tile.
"""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

BASE = {(x, y) for x in range(4) for y in range(4)}
NOTCH_LEFT = {(0, 0), (0, 1)}
NOTCH_TOP = {(1, 3), (2, 3)}
PROTRUSION_RIGHT = {(x + 4, y) for x, y in NOTCH_LEFT}
PROTRUSION_BOTTOM = {(x, y - 4) for x, y in NOTCH_TOP}
TILE = (BASE - NOTCH_LEFT - NOTCH_TOP) | PROTRUSION_RIGHT | PROTRUSION_BOTTOM
STEP = 10.0


def verify():
    assert len(BASE) == 16
    assert len(TILE) == 16, len(TILE)
    assert PROTRUSION_RIGHT == {(4, 0), (4, 1)}
    assert PROTRUSION_BOTTOM == {(1, -1), (2, -1)}
    assert TILE == (BASE - NOTCH_LEFT - NOTCH_TOP | PROTRUSION_RIGHT | PROTRUSION_BOTTOM)
    # one connected piece
    todo = [next(iter(TILE))]
    seen = set(todo)
    while todo:
        x, y = todo.pop()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + dx, y + dy)
            if q in TILE and q not in seen:
                seen.add(q)
                todo.append(q)
    assert seen == TILE
    # the two notch-and-move moves preserve the cell count and the shape
    assert len(BASE - NOTCH_LEFT | PROTRUSION_RIGHT) == 16
    # translation by (4, 0) and (0, 4) tiles the plane: no overlap, full cover
    copies = [{(x + 4 * i, y + 4 * j) for x, y in TILE} for i in range(-1, 7) for j in range(-1, 7)]
    coverage = {}
    for cells in copies:
        for cell in cells:
            coverage[cell] = coverage.get(cell, 0) + 1
    assert max(coverage.values()) == 1, "copies overlap"
    region = [(x, y) for x in range(16) for y in range(20)]
    assert all(coverage.get(c) == 1 for c in region), "gap in the 16 x 20 region"
    assert sum(1 for c in region) == 320
    assert 320 / len(TILE) == 20
    return {"tile_cells": len(TILE), "tiles_in_grid": 20}


def cells_svg(cells, cell_mm=STEP, width=None, height=None, fill="#fff", stroke="#111", lw=0.5, grid=True, margin=3.0):
    """Draw a set of unit cells on a light 1 cm grid."""
    xs = [x for x, y in cells]
    ys = [y for x, y in cells]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    w = (maxx - minx + 1) * cell_mm + 2 * margin if width is None else width
    h = (maxy - miny + 1) * cell_mm + 2 * margin if height is None else height
    offx = margin + (-minx) * cell_mm
    offy = margin + (maxy + 1) * cell_mm

    def px(x):
        return offx + x * cell_mm

    def py(y):
        return offy - y * cell_mm

    out = [f'<svg class="tile" viewBox="0 0 {w:.1f} {h:.1f}" direction="ltr">']
    if grid:
        for x in range(minx, maxx + 2):
            out.append(f'<line x1="{px(x):.2f}" y1="{py(maxy + 1):.2f}" x2="{px(x):.2f}" y2="{py(miny):.2f}" stroke="#ddd" stroke-width="0.22"/>')
        for y in range(miny, maxy + 2):
            out.append(f'<line x1="{px(minx):.2f}" y1="{py(y):.2f}" x2="{px(maxx + 1):.2f}" y2="{py(y):.2f}" stroke="#ddd" stroke-width="0.22"/>')
    for x, y in cells:
        out.append(f'<rect x="{px(x):.2f}" y="{py(y + 1):.2f}" width="{cell_mm}" height="{cell_mm}" fill="{fill}" stroke="#999" stroke-width="0.18"/>')
    # thick outer outline: every edge that separates a cell from a non-cell
    edges = {}
    for x, y in cells:
        for (x1, y1, x2, y2) in ((x, y, x + 1, y), (x, y + 1, x + 1, y + 1), (x, y, x, y + 1), (x + 1, y, x + 1, y + 1)):
            key = tuple(sorted(((x1, y1), (x2, y2))))
            # an edge is on the boundary if the neighbouring cell is absent
            if x1 == x2:
                nb = (x - 1, y) if x1 == x else (x, y)
            else:
                nb = (x, y - 1) if y1 == y else (x, y)
            edges[key] = edges.get(key, 0) + (0 if nb in cells else 1)
    for (a, b), n in edges.items():
        if n:
            out.append(f'<line x1="{px(a[0]):.2f}" y1="{py(a[1]):.2f}" x2="{px(b[0]):.2f}" y2="{py(b[1]):.2f}" stroke="{stroke}" stroke-width="{lw}"/>')
    out.append("</svg>")
    return "".join(out)


def construction_svg(cell_mm=9.0):
    """The 4 x 4 square with the two notches and the two moved pieces."""
    cells = {(x, y) for x in range(4) for y in range(4)}
    margin = 3.0
    width = 5 * cell_mm + 2 * margin
    height = 5 * cell_mm + 2 * margin
    offx = margin
    offy = margin + 4 * cell_mm

    def px(x):
        return offx + x * cell_mm

    def py(y):
        return offy - y * cell_mm

    out = [f'<svg class="tile" viewBox="0 0 {width:.1f} {height:.1f}" direction="ltr">']
    for x in range(6):
        out.append(f'<line x1="{px(x):.2f}" y1="{py(4):.2f}" x2="{px(x):.2f}" y2="{py(-1):.2f}" stroke="#ddd" stroke-width="0.22"/>')
    for y in range(-1, 5):
        out.append(f'<line x1="{px(0):.2f}" y1="{py(y):.2f}" x2="{px(5):.2f}" y2="{py(y):.2f}" stroke="#ddd" stroke-width="0.22"/>')
    for x, y in cells:
        out.append(f'<rect x="{px(x):.2f}" y="{py(y + 1):.2f}" width="{cell_mm}" height="{cell_mm}" fill="#fff" stroke="#999" stroke-width="0.25"/>')
    for x, y in PROTRUSION_RIGHT | PROTRUSION_BOTTOM:
        out.append(f'<rect x="{px(x):.2f}" y="{py(y + 1):.2f}" width="{cell_mm}" height="{cell_mm}" fill="#dcdcdc" stroke="#666" stroke-width="0.25"/>')
    for x, y in NOTCH_LEFT | NOTCH_TOP:
        out.append(f'<rect x="{px(x):.2f}" y="{py(y + 1):.2f}" width="{cell_mm}" height="{cell_mm}" fill="url(#h)" stroke="#666" stroke-width="0.25" stroke-dasharray="1.4 1.1"/>')
    out.insert(1, '<defs><pattern id="h" width="2.2" height="2.2" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="2.2" stroke="#888" stroke-width="0.35"/></pattern></defs>')
    out.append("</svg>")
    return "".join(out)


def demo_svg(cell_mm=9.0):
    """Two translated copies of the tile on a light grid."""
    margin = 3.0
    width = 9 * cell_mm + 2 * margin
    height = 5 * cell_mm + 2 * margin
    offx = margin
    offy = margin + 4 * cell_mm

    def px(x):
        return offx + x * cell_mm

    def py(y):
        return offy - y * cell_mm

    out = [f'<svg class="tile" viewBox="0 0 {width:.1f} {height:.1f}" direction="ltr">']
    for x in range(10):
        out.append(f'<line x1="{px(x):.2f}" y1="{py(4):.2f}" x2="{px(x):.2f}" y2="{py(-1):.2f}" stroke="#ddd" stroke-width="0.22"/>')
    for y in range(-1, 5):
        out.append(f'<line x1="{px(0):.2f}" y1="{py(y):.2f}" x2="{px(9):.2f}" y2="{py(y):.2f}" stroke="#ddd" stroke-width="0.22"/>')
    for x, y in TILE:
        out.append(f'<rect x="{px(x):.2f}" y="{py(y + 1):.2f}" width="{cell_mm}" height="{cell_mm}" fill="#f2f2f2" stroke="#111" stroke-width="0.55"/>')
    for x, y in {(x + 4, y) for x, y in TILE}:
        out.append(f'<rect x="{px(x):.2f}" y="{py(y + 1):.2f}" width="{cell_mm}" height="{cell_mm}" fill="none" stroke="#666" stroke-width="0.5" stroke-dasharray="1.6 1.3"/>')
    out.append("</svg>")
    return "".join(out)


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.page{width:210mm;height:297mm;padding:9mm 12mm 7.5mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden}
.page:last-of-type{page-break-after:auto}
header{display:flex;justify-content:space-between;align-items:flex-start;gap:5mm;border-bottom:1.2pt solid #111;padding-bottom:2.2mm;margin-bottom:3mm}
h1{font-size:20pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10.2pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.07em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.4pt;margin:0 0 1.2mm;font-weight:700}
.how{border:0.7pt solid #555;border-inline-start:2mm solid #111;padding:2.2mm 3mm;margin-bottom:3mm}
.how p{font-size:8.9pt;line-height:1.36;margin:0}
.diagrams{display:flex;gap:4mm;align-items:center;justify-content:center;margin-bottom:3mm;direction:ltr}
.diagrams figure{margin:0;text-align:center}
.diagrams .tile{width:58mm;height:58mm}
.diagrams .arrow{font-size:18pt;font-weight:700}
.cap{font-size:7.8pt;color:#444;margin-top:1mm}
.tilebox{border:0.7pt dashed #555;padding:2.4mm;display:flex;gap:6mm;align-items:center;margin-bottom:2.6mm}
.demo{border:0.7pt solid #555;padding:2mm 2.6mm;display:flex;gap:5mm;align-items:center}
.demo .txt{flex:1;font-size:8.6pt;line-height:1.34}
.demo h2{margin-bottom:.8mm}
.demo .tile{width:92mm;height:52mm;flex:none}
.tilebox .tile{width:56mm;height:56mm}
.tilebox .txt{flex:1;font-size:8.8pt;line-height:1.36}
.gridwrap{flex:1;display:flex;align-items:center;justify-content:center;margin:1mm 0}
.gridwrap .tile{width:160mm;height:200mm}
.challenge{border:0.7pt dashed #555;padding:2mm 2.6mm;margin-top:1mm}
.challenge h2{margin-bottom:1mm}
.challenge ol{margin:0;padding-inline-start:4.6mm;font-size:8.5pt;line-height:1.32}
.challenge li{margin-bottom:.6mm}
.ans{font-size:8.2pt;color:#333;margin-top:1.2mm}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
html[dir=rtl] .how{border-inline-start:2mm solid #111}
"""


def page1(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag_make'])}</div></header>
    <section class="how"><h2>{escape(t['how_heading'])}</h2><p>{escape(t['how_text'])}</p></section>
    <div class="diagrams"><figure>{construction_svg()}<div class="cap">4 × 4</div></figure><div class="arrow">→</div><figure>{cells_svg(TILE, cell_mm=9.0)}<div class="cap">16</div></figure></div>
    <div class="tilebox"><div class="txt"><h2>{escape(t['tile_heading'])}</h2><p>{escape(t['tile_note'])}</p></div>{cells_svg(TILE, cell_mm=10.0, lw=1.0)}</div>
    <div class="demo"><div class="txt"><h2>{escape(t['demo_heading'])}</h2><p>{escape(t['demo_note'])}</p></div>{demo_svg()}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['grid_heading'])}</h1><p class="lead">{escape(t['grid_text'])}</p></div><div class="tag">{escape(t['tag_tile'])}</div></header>
    <div class="gridwrap">{grid_svg(16, 20)}</div>
    <section class="challenge"><h2>{escape(t['challenge_heading'])}</h2><ol><li>{escape(t['q1'])}</li><li>{escape(t['q2'])}</li><li>{escape(t['q3'])}</li></ol><p class="ans">{escape(t['answers'])}</p></section>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">2 / 2</span></footer>
  </section>"""


def grid_svg(cols=16, rows=20, cell_mm=10.0, margin=2.0):
    width = cols * cell_mm + 2 * margin
    height = rows * cell_mm + 2 * margin
    out = [f'<svg class="tile" viewBox="0 0 {width:.1f} {height:.1f}" direction="ltr">']
    for i in range(cols + 1):
        x = margin + i * cell_mm
        out.append(f'<line x1="{x:.2f}" y1="{margin:.2f}" x2="{x:.2f}" y2="{margin + rows * cell_mm:.2f}" stroke="#bbb" stroke-width="0.3"/>')
    for j in range(rows + 1):
        y = margin + j * cell_mm
        out.append(f'<line x1="{margin:.2f}" y1="{y:.2f}" x2="{margin + cols * cell_mm:.2f}" y2="{y:.2f}" stroke="#bbb" stroke-width="0.3"/>')
    # a faint starter copy of the tile, bbox shifted to y 0..4
    for x, y in TILE:
        yy = y + 1
        out.append(f'<rect x="{margin + x * cell_mm:.2f}" y="{margin + (4 - yy) * cell_mm:.2f}" width="{cell_mm}" height="{cell_mm}" fill="none" stroke="#777" stroke-width="0.45" stroke-dasharray="1.6 1.3"/>')
    out.append("</svg>")
    return "".join(out)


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
