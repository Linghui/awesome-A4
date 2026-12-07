#!/usr/bin/env python3
"""Render six domino-tiling puzzles and a solver-checked answer key."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

SHAPES = [
    {(x, y) for x in range(4) for y in range(3)},                                   # 4 x 3 rectangle
    {(x, 3) for x in range(5)} | {(2, y) for y in range(3)},                         # T
    {(1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2), (2, 2), (1, 3), (2, 3)},# cross
    {(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (3, 3), (1, 1), (2, 1)},  # U
    {(0, 0), (1, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (0, 3), (1, 3), (2, 3), (3, 3), (2, 1)},  # ramp
    {(x, y) for x in range(4) for y in range(5)},                                   # 4 x 5 rectangle
]


def tilings(cells, cap=100000):
    remaining = set(cells)
    out = []

    def rec(rem, acc):
        if len(out) >= cap:
            return
        if not rem:
            out.append(list(acc))
            return
        cell = min(rem, key=lambda p: (p[1], p[0]))
        x, y = cell
        for dx, dy in ((1, 0), (0, 1)):
            other = (x + dx, y + dy)
            if other in rem:
                acc.append((cell, other))
                rec(rem - {cell, other}, acc)
                acc.pop()

    rec(remaining, [])
    return out


def parity(cells):
    dark = sum(1 for x, y in cells if (x + y) % 2 == 0)
    return dark, len(cells) - dark


def verify():
    assert len(SHAPES) == 6
    found = []
    for index, cells in enumerate(SHAPES, 1):
        assert len(cells) % 2 == 0
        dark, light = parity(cells)
        assert dark == light, (index, dark, light)
        ts = tilings(cells)
        assert ts, index
        found.append(len(ts))
        # the printed answer must be a valid partition into adjacent pairs
        answer = ts[0]
        covered = [c for pair in answer for c in pair]
        assert sorted(covered) == sorted(cells)
        for a, b in answer:
            assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
    assert found[1] == 1, found
    return {"puzzles": 6, "tilings": found}


def shape_svg(cells, cell=10.0, tiling=None):
    xs = [x for x, y in cells]
    ys = [y for x, y in cells]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    margin = 3.0
    width = (maxx - minx + 1) * cell + 2 * margin
    height = (maxy - miny + 2) * cell + 2 * margin

    def px(x):
        return margin + (x - minx) * cell

    def py(y):
        return margin + (maxy + 1 - y) * cell

    out = [f'<svg class="dom" viewBox="0 0 {width:.1f} {height:.1f}" style="width:{width:.1f}mm;height:{height:.1f}mm" direction="ltr">']
    # light grid
    for x in range(minx, maxx + 2):
        out.append(f'<line x1="{px(x):.2f}" y1="{py(maxy):.2f}" x2="{px(x):.2f}" y2="{py(miny - 1):.2f}" stroke="#ddd" stroke-width="0.2"/>')
    for y in range(miny - 1, maxy + 1):
        out.append(f'<line x1="{px(minx):.2f}" y1="{py(y):.2f}" x2="{px(maxx + 1):.2f}" y2="{py(y):.2f}" stroke="#ddd" stroke-width="0.2"/>')
    for x, y in cells:
        out.append(f'<rect x="{px(x):.2f}" y="{py(y + 1):.2f}" width="{cell}" height="{cell}" fill="#fff" stroke="#aaa" stroke-width="0.15"/>')
    # outline
    edges = {}
    for x, y in cells:
        for (x1, y1, x2, y2) in ((x, y, x + 1, y), (x, y + 1, x + 1, y + 1), (x, y, x, y + 1), (x + 1, y, x + 1, y + 1)):
            key = tuple(sorted(((x1, y1), (x2, y2))))
            if x1 == x2:
                nb = (x - 1, y) if x1 == x else (x + 1, y)
            else:
                nb = (x, y - 1) if y1 == y else (x, y + 1)
            edges[key] = edges.get(key, 0) + (0 if nb in cells else 1)
    for (a, b), n in edges.items():
        if n:
            out.append(f'<line x1="{px(a[0]):.2f}" y1="{py(a[1]):.2f}" x2="{px(b[0]):.2f}" y2="{py(b[1]):.2f}" stroke="#111" stroke-width="0.9"/>')
    if tiling:
        for i, (a, b) in enumerate(tiling):
            if i % 2 == 0:
                for x, y in (a, b):
                    out.append(f'<rect x="{px(x):.2f}" y="{py(y + 1):.2f}" width="{cell}" height="{cell}" fill="#e2e2e2"/>')
            # thick seam for each domino
            ax, ay = a
            bx, by = b
            if ax == bx:
                ytop = max(ay, by)
                out.append(f'<line x1="{px(ax):.2f}" y1="{py(ytop):.2f}" x2="{px(ax + 1):.2f}" y2="{py(ytop):.2f}" stroke="#111" stroke-width="0.5" stroke-dasharray="1.2 1"/>')
            else:
                xleft = max(ax, bx)
                out.append(f'<line x1="{px(xleft):.2f}" y1="{py(ay):.2f}" x2="{px(xleft):.2f}" y2="{py(ay + 1):.2f}" stroke="#111" stroke-width="0.5" stroke-dasharray="1.2 1"/>')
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
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.4pt;margin:0 0 1.2mm;font-weight:700}
.tips{border:0.7pt solid #555;border-inline-start:2mm solid #111;padding:2mm 2.6mm;margin-bottom:2.4mm}
.tips ul{margin:0;padding-inline-start:4.6mm;font-size:8.5pt;line-height:1.32}
.puzzles{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr);gap:2.4mm;align-items:center;justify-items:center}
.panel{text-align:center}
.dom{display:block;direction:ltr;margin:0 auto}
.caption{font-size:8.2pt;color:#333;margin-top:.8mm}
.answers{flex:1;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);gap:2.4mm;align-items:center;justify-items:center}
.note{font-size:8pt;color:#444;margin-top:1mm}
.ansnote{font-size:8.2pt;color:#333;margin-top:1.6mm;border-top:.6pt solid #999;padding-top:1.4mm}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    panels = "".join(
        f'<div class="panel">{shape_svg(cells, 11.0)}<div class="caption"><bdi dir="ltr">{i}</bdi></div></div>'
        for i, cells in enumerate(SHAPES, 1)
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <section class="tips"><h2>{escape(t['tips'])}</h2><ul><li>{escape(t['tip1'])}</li><li>{escape(t['tip2'])}</li></ul></section>
    <div class="puzzles">{panels}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    answers = ""
    for i, cells in enumerate(SHAPES, 1):
        ts = tilings(cells)
        label = t["unique"] if len(ts) == 1 else t["note"]
        answers += f'<div class="panel">{shape_svg(cells, 7.0, ts[0])}<div class="caption"><bdi dir="ltr">{i}</bdi> · {escape(label)}</div></div>'
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['answers'])}</h1><p class="lead">{escape(t['summary'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <div class="answers">{answers}</div>
    <p class="ansnote">{escape(t['tip2'])}</p>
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
