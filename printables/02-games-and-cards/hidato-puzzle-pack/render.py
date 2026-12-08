#!/usr/bin/env python3
"""Render four Hidato puzzles and a solver-checked answer key."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
PUZZLES = [
    (5, {(4, 1): 1, (3, 2): 25, (2, 2): 24, (1, 3): 13, (2, 1): 20, (3, 1): 19, (3, 4): 15, (0, 1): 7, (1, 1): 8, (1, 4): 12}),
    (5, {(3, 4): 1, (1, 2): 25, (2, 3): 17, (4, 0): 6, (1, 0): 20, (1, 1): 24, (1, 3): 16, (0, 4): 14, (4, 3): 3, (4, 2): 4, (2, 1): 19, (2, 2): 18}),
    (6, {(4, 5): 1, (5, 0): 36, (2, 4): 23, (1, 4): 11, (4, 1): 33, (2, 0): 18, (4, 3): 28, (0, 0): 15, (5, 1): 34, (3, 4): 24, (3, 0): 19, (5, 4): 3, (1, 0): 16, (3, 3): 27, (5, 2): 29, (0, 4): 10, (3, 1): 32, (0, 1): 14, (1, 3): 22, (1, 2): 21}),
    (6, {(1, 3): 1, (1, 1): 36, (4, 2): 24, (2, 2): 29, (0, 3): 3, (5, 4): 13, (4, 1): 23, (2, 4): 9, (2, 1): 34, (3, 4): 16, (3, 3): 25, (4, 4): 15, (1, 0): 33, (2, 3): 26, (0, 5): 5, (1, 4): 7, (0, 2): 2}),
]


def solve(n, clues, cap=2):
    grid = dict(clues)
    pos = {v: c for c, v in clues.items()}
    sols = []

    def rec(k):
        if len(sols) >= cap:
            return
        if k == n * n + 1:
            sols.append(dict(grid))
            return
        if k in pos:
            rec(k + 1)
            return
        px, py = pos[k - 1]
        for dx, dy in DIRS:
            p = (px + dx, py + dy)
            if 0 <= p[0] < n and 0 <= p[1] < n and p not in grid:
                grid[p] = k
                pos[k] = p
                rec(k + 1)
                del grid[p]
                del pos[k]
                if len(sols) >= cap:
                    return

    rec(1)
    return sols


def verify():
    files = sorted((HERE / "translations").glob("*.json"))
    assert len(files) == 7
    for p in files:
        t = json.loads(p.read_text(encoding="utf-8"))
        for key in ("title", "summary", "instructions", "rules_heading", "rule1", "rule2", "rule3",
                    "answers", "tip", "tag"):
            assert str(t.get(key, "")).strip(), (p.stem, key)
    solutions = []
    for n, clues in PUZZLES:
        sols = solve(n, clues)
        assert len(sols) == 1, (n, len(sols))
        sol = sols[0]
        assert sorted(sol.values()) == list(range(1, n * n + 1))
        for k in range(1, n * n):
            a = next(c for c, v in sol.items() if v == k)
            b = next(c for c, v in sol.items() if v == k + 1)
            assert max(abs(a[0] - b[0]), abs(a[1] - b[1])) == 1, (k, a, b)
        for c, v in clues.items():
            assert sol[c] == v
        solutions.append(sol)
    return {"puzzles": 4, "givens": [len(c) for _, c in PUZZLES]}


def grid_svg(n, values, cell, filled_all):
    size = n * cell
    out = [f'<svg class="grid" viewBox="0 0 {size:.1f} {size:.1f}" style="width:{size:.1f}mm;height:{size:.1f}mm" direction="ltr">']
    for y in range(n):
        for x in range(n):
            v = values.get((x, y))
            fill = "#f0f0f0" if (v is not None and not filled_all) else "#fff"
            out.append(f'<rect x="{x*cell:.1f}" y="{y*cell:.1f}" width="{cell:.1f}" height="{cell:.1f}" fill="{fill}" stroke="#111" stroke-width="0.4"/>')
            if v is not None:
                fs = cell * 0.46
                weight = "700" if not filled_all else "400"
                out.append(f'<text x="{x*cell + cell/2:.1f}" y="{y*cell + cell/2 + fs*0.35:.1f}" font-size="{fs:.1f}" text-anchor="middle" font-weight="{weight}" fill="#111" stroke="none" font-family="sans-serif">{v}</text>')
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
.rules{border:.7pt solid #555;border-inline-start:2mm solid #111;padding:2mm 2.6mm;margin-bottom:2.4mm}
.rules ul{margin:0;padding-inline-start:4.6mm;font-size:8.8pt;line-height:1.34}
.grids{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:2.4mm;align-items:center;justify-items:center}
.cellwrap{text-align:center}
.num{font-size:8.2pt;color:#333;margin-top:.8mm}
.grid{display:block;direction:ltr}
.tip{font-size:8.8pt;border-top:.6pt solid #999;padding-top:1.4mm;margin-top:1.4mm}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    grids = "".join(f'<div class="cellwrap">{grid_svg(n, clues, 11.0, False)}<div class="num"><bdi dir="ltr">{i}</bdi></div></div>' for i, (n, clues) in enumerate(PUZZLES, 1))
    rules = "".join(f"<li>{escape(t[f'rule{i}'])}</li>" for i in range(1, 4))
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <section class="rules"><h2>{escape(t['rules_heading'])}</h2><ul>{rules}</ul></section>
    <div class="grids">{grids}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    grids = ""
    for i, (n, clues) in enumerate(PUZZLES, 1):
        sol = solve(n, clues)[0]
        grids += f'<div class="cellwrap">{grid_svg(n, sol, 7.0, True)}<div class="num"><bdi dir="ltr">{i}</bdi></div></div>'
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['answers'])}</h1><p class="lead">{escape(t['summary'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <div class="grids">{grids}</div>
    <p class="tip">{escape(t['tip'])}</p>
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
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(t['title'])}</title><style>{CSS}</style></head>
<body>{page1(t)}{page2(t)}</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
