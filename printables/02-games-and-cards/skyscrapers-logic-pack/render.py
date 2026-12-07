#!/usr/bin/env python3
"""Render four skyscraper logic puzzles, each with a solver-proved unique solution."""
import json
from html import escape
from itertools import permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

# solution grid and printed clues: (side, index, value)
# side 0 = left of a row, 1 = right, 2 = top of a column, 3 = bottom
PUZZLES = [
    ([[2, 1, 3, 4], [3, 4, 2, 1], [4, 2, 1, 3], [1, 3, 4, 2]],
     [(0, 0, 3), (0, 1, 2), (0, 3, 3), (1, 2, 2), (1, 3, 2), (2, 0, 3), (2, 3, 1), (3, 0, 2), (3, 3, 3)]),
    ([[1, 2, 3, 4], [3, 4, 1, 2], [2, 3, 4, 1], [4, 1, 2, 3]],
     [(0, 0, 4), (0, 1, 2), (0, 2, 3), (0, 3, 1), (1, 0, 1), (1, 3, 2), (3, 1, 3), (3, 2, 2), (3, 3, 2)]),
    ([[3, 1, 2, 5, 4], [1, 2, 5, 4, 3], [2, 5, 4, 3, 1], [4, 3, 1, 2, 5], [5, 4, 3, 1, 2]],
     [(0, 1, 3), (0, 2, 2), (1, 0, 2), (1, 2, 4), (1, 4, 4), (2, 0, 3), (2, 1, 3), (2, 2, 2), (2, 3, 1), (2, 4, 2), (3, 0, 1), (3, 3, 5)]),
    ([[3, 4, 2, 1, 5], [1, 3, 4, 5, 2], [2, 5, 1, 4, 3], [5, 1, 3, 2, 4], [4, 2, 5, 3, 1]],
     [(0, 0, 3), (0, 2, 2), (1, 3, 2), (1, 4, 3), (2, 0, 2), (2, 1, 2), (2, 2, 3), (2, 4, 1), (3, 0, 2), (3, 1, 2), (3, 3, 3), (3, 4, 3)]),
]


def visible(seq):
    best = seen = 0
    for value in seq:
        if value > best:
            best = value
            seen += 1
    return seen


def full_clues(sol):
    n = len(sol)
    clues = []
    for i in range(n):
        clues.append((0, i, visible(sol[i])))
        clues.append((1, i, visible(sol[i][::-1])))
    for j in range(n):
        col = [sol[i][j] for i in range(n)]
        clues.append((2, j, visible(col)))
        clues.append((3, j, visible(col[::-1])))
    return clues


def solve(n, clues, cap=2):
    want = {(side, index): value for side, index, value in clues}
    rows = list(permutations(range(1, n + 1)))
    solutions = []
    grid = []

    def search(used):
        if len(solutions) >= cap:
            return
        r = len(grid)
        if r == n:
            for j in range(n):
                col = [grid[i][j] for i in range(n)]
                if (2, j) in want and visible(col) != want[(2, j)]:
                    return
                if (3, j) in want and visible(col[::-1]) != want[(3, j)]:
                    return
            solutions.append([row[:] for row in grid])
            return
        for row in rows:
            if any(row[j] in used[j] for j in range(n)):
                continue
            if (0, r) in want and visible(row) != want[(0, r)]:
                continue
            if (1, r) in want and visible(row[::-1]) != want[(1, r)]:
                continue
            ok = True
            for j in range(n):
                if (2, j) in want:
                    partial = [grid[i][j] for i in range(r)] + [row[j]]
                    if visible(partial) > want[(2, j)]:
                        ok = False
                        break
            if not ok:
                continue
            grid.append(row)
            for j in range(n):
                used[j].add(row[j])
            search(used)
            for j in range(n):
                used[j].discard(row[j])
            grid.pop()
            if len(solutions) >= cap:
                return

    search([set() for _ in range(n)])
    return solutions


def verify():
    assert len(PUZZLES) == 4
    for index, (sol, clues) in enumerate(PUZZLES, 1):
        n = len(sol)
        assert n in (4, 5)
        for row in sol:
            assert sorted(row) == list(range(1, n + 1))
        for j in range(n):
            assert sorted(sol[i][j] for i in range(n)) == list(range(1, n + 1))
        expected = {(s, i): v for s, i, v in full_clues(sol)}
        for side, i, value in clues:
            assert expected[(side, i)] == value, (index, side, i, value)
        found = solve(n, clues)
        assert len(found) == 1, (index, len(found))
        assert [list(row) for row in found[0]] == sol, (index, "another solution")
    return {"puzzles": 4, "unique": 4}


def puzzle_svg(sol, clues, cell):
    n = len(sol)
    margin = 8.0
    size = n * cell
    total = size + 2 * margin
    want = {(side, index): value for side, index, value in clues}
    out = [f'<svg class="sky" viewBox="0 0 {total:.1f} {total:.1f}" style="width:{total:.1f}mm;height:{total:.1f}mm" direction="ltr">']
    for i in range(n + 1):
        pos = margin + i * cell
        out.append(f'<line x1="{pos:.2f}" y1="{margin:.2f}" x2="{pos:.2f}" y2="{margin + size:.2f}" stroke="#111" stroke-width="{0.9 if i in (0, n) else 0.4}"/>')
        out.append(f'<line x1="{margin:.2f}" y1="{pos:.2f}" x2="{margin + size:.2f}" y2="{pos:.2f}" stroke="#111" stroke-width="{0.9 if i in (0, n) else 0.4}"/>')
    for (side, index), value in want.items():
        if side == 0:
            x, y, anchor = margin - 2.4, margin + (index + 0.5) * cell + 1.5, "end"
        elif side == 1:
            x, y, anchor = margin + size + 2.4, margin + (index + 0.5) * cell + 1.5, "start"
        elif side == 2:
            x, y, anchor = margin + (index + 0.5) * cell, margin - 2.4, "middle"
        else:
            x, y, anchor = margin + (index + 0.5) * cell, margin + size + 5.6, "middle"
        out.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="4.4" font-weight="700" fill="#111">{value}</text>')
    out.append("</svg>")
    return "".join(out)


def answer_svg(sol, cell=4.5):
    n = len(sol)
    size = n * cell
    out = [f'<svg class="skyans" viewBox="0 0 0 0" style="width:{0}mm" direction="ltr">']
    out = [f'<svg class="skyans" viewBox="0 0 {size:.1f} {size:.1f}" style="width:{size:.1f}mm;height:{size:.1f}mm" direction="ltr">']
    for i in range(n + 1):
        pos = i * cell
        out.append(f'<line x1="{pos:.2f}" y1="0" x2="{pos:.2f}" y2="{size:.2f}" stroke="#111" stroke-width="0.4"/>')
        out.append(f'<line x1="0" y1="{pos:.2f}" x2="{size:.2f}" y2="{pos:.2f}" stroke="#111" stroke-width="0.4"/>')
    for i in range(n):
        for j in range(n):
            out.append(f'<text x="{(j + 0.5) * cell:.2f}" y="{(i + 0.62) * cell:.2f}" text-anchor="middle" font-size="{cell * 0.62:.2f}" fill="#111">{sol[i][j]}</text>')
    out.append("</svg>")
    return "".join(out)


def blank_svg(n=5, cell=12.0):
    size = n * cell
    margin = 8.0
    total = size + 2 * margin
    out = [f'<svg class="sky" viewBox="0 0 {total:.1f} {total:.1f}" style="width:{total:.1f}mm;height:{total:.1f}mm" direction="ltr">']
    for i in range(n + 1):
        pos = margin + i * cell
        out.append(f'<line x1="{pos:.2f}" y1="{margin:.2f}" x2="{pos:.2f}" y2="{margin + size:.2f}" stroke="#111" stroke-width="{0.9 if i in (0, n) else 0.4}"/>')
        out.append(f'<line x1="{margin:.2f}" y1="{pos:.2f}" x2="{margin + size:.2f}" y2="{pos:.2f}" stroke="#111" stroke-width="{0.9 if i in (0, n) else 0.4}"/>')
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
h1{font-size:19pt;line-height:1.14;margin:0;font-weight:700}
.lead{font-size:10pt;margin:1mm 0 0}
.meta{font-size:7.8pt;color:#555;margin:.8mm 0 0}
.tag{border:1pt solid #111;padding:.7mm 2mm;font-size:6.8pt;font-weight:700;letter-spacing:.06em;white-space:nowrap;margin-top:1mm}
h2{font-size:10.2pt;margin:0 0 1.2mm;font-weight:700}
.rules{border:0.7pt solid #555;border-inline-start:2mm solid #111;padding:2mm 2.6mm;margin-bottom:2.6mm}
.rules ul{margin:0;padding-inline-start:4.6mm;font-size:8.4pt;line-height:1.32}
.puzzles{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:2mm;align-items:center;justify-items:center}
.panel{text-align:center}
.sky{display:block;direction:ltr;margin:0 auto}
.caption{font-size:8pt;color:#444;margin-top:.8mm}
.answers{margin-top:1mm}
.answers h2{margin-bottom:1.6mm}
.ansrow{display:flex;gap:8mm;align-items:flex-end;justify-content:center;direction:ltr}
.ansitem{text-align:center}
.skyans{display:block;direction:ltr;margin:0 auto}
.ansitem .n{font-size:7.6pt;font-weight:700;margin-top:.8mm}
.own{display:flex;gap:6mm;align-items:center;border:0.7pt dashed #555;padding:2mm 2.6mm;margin-top:3mm}
.own .txt{flex:1;font-size:8.7pt;line-height:1.34}
.tips{border:0.7pt solid #555;padding:2mm 2.6mm;margin-top:3mm;font-size:8.5pt;line-height:1.34}
.tips h2{margin-bottom:.8mm}
footer{margin-top:auto;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
.p2{justify-content:space-between}
.p2 .answers,.p2 .own,.p2 .tips{margin-top:0}
.p2 footer{margin-top:0}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    panels = ""
    for i, (sol, clues) in enumerate(PUZZLES, 1):
        cell = 15.0 if len(sol) == 4 else 13.0
        panels += f'<div class="panel">{puzzle_svg(sol, clues, cell)}<div class="caption"><bdi dir="ltr">{i} · {len(sol)} × {len(sol)}</bdi></div></div>'
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <section class="rules"><h2>{escape(t['rules_heading'])}</h2><ul><li>{escape(t['rule1'])}</li><li>{escape(t['rule2'])}</li><li>{escape(t['rule3'])}</li></ul></section>
    <div class="puzzles">{panels}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    answers = "".join(
        f'<div class="ansitem">{answer_svg(sol)}<div class="n">{i}</div></div>'
        for i, (sol, _) in enumerate(PUZZLES, 1)
    )
    return f"""
  <section class="page p2">
    <header><div><h1>{escape(t['answers_heading'])}</h1><p class="lead">{escape(t['summary'])}</p></div><div class="tag">{escape(t['tag'])}</div></header>
    <section class="answers"><div class="ansrow">{answers}</div></section>
    <div class="own"><div class="txt"><h2>{escape(t['own_heading'])}</h2><p>{escape(t['own_note'])}</p></div>{blank_svg()}</div>
    <section class="tips"><h2>{escape(t['tips_heading'])}</h2><p style="margin:0">{escape(t['tip'])}</p></section>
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
