#!/usr/bin/env python3
"""Render six nonogram puzzles with a solver-checked unique solution.

The same solution grids drive the clues, the printed puzzles and the answer key.
Every puzzle is proved to have exactly one solution on each build.
"""
import json
from html import escape
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

PUZZLES = [
    [[0, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 1, 1, 0], [0, 0, 1, 0, 0]],   # heart
    [[0, 0, 1, 0, 0], [0, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 0, 1, 0, 1]],   # house
    [[0, 0, 1, 0, 0], [0, 1, 1, 1, 0], [1, 1, 1, 1, 1], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0]],   # arrow
    [[1, 0, 0, 0, 1], [1, 0, 0, 0, 1], [1, 0, 0, 0, 1], [0, 1, 1, 1, 0], [0, 0, 1, 0, 0]],   # cup
    [[0, 0, 1, 1, 1, 1, 0, 0], [0, 1, 1, 1, 1, 1, 1, 0], [1, 1, 0, 1, 1, 0, 1, 1], [1, 1, 0, 1, 1, 0, 1, 1],
     [1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 0, 1, 0, 1, 1, 0], [0, 1, 1, 0, 0, 1, 1, 0]],  # cat
    [[0, 0, 0, 0, 1, 1, 0, 0], [0, 0, 0, 1, 1, 1, 1, 0], [0, 0, 1, 1, 1, 1, 1, 1], [0, 1, 1, 1, 1, 1, 1, 1],
     [1, 1, 1, 1, 1, 1, 1, 1], [0, 0, 0, 1, 1, 1, 1, 0], [0, 0, 0, 0, 1, 1, 0, 0], [0, 0, 0, 1, 1, 1, 1, 0]],  # tree
]


def clues(line):
    out, run = [], 0
    for value in line:
        if value:
            run += 1
        elif run:
            out.append(run)
            run = 0
    if run:
        out.append(run)
    return tuple(out) or (0,)


def patterns(length, clue):
    if clue == (0,):
        return [tuple([0] * length)]
    found = []
    for starts in product(range(length + 1), repeat=len(clue)):
        line = [0] * length
        end = -1
        ok = True
        for start, count in zip(starts, clue):
            if start <= end or start + count > length:
                ok = False
                break
            for i in range(start, start + count):
                line[i] = 1
            end = start + count
        if ok and clues(line) == clue:
            found.append(tuple(line))
    return found


def solve(rows, cols, cap=2):
    n, m = len(rows), len(cols)
    rp = [patterns(m, tuple(c)) for c in rows]
    cp = [patterns(n, tuple(c)) for c in cols]
    if any(not p for p in rp + cp):
        return []
    solutions = []

    def search(grid):
        if len(solutions) >= cap:
            return
        g = [row[:] for row in grid]
        changed = True
        while changed:
            changed = False
            for i in range(n):
                cand = [p for p in rp[i] if all(g[i][j] == -1 or g[i][j] == p[j] for j in range(m))]
                if not cand:
                    return
                if len(cand) == 1:
                    for j in range(m):
                        if g[i][j] != cand[0][j]:
                            if g[i][j] != -1:
                                return
                            g[i][j] = cand[0][j]
                            changed = True
            for j in range(m):
                cand = [p for p in cp[j] if all(g[i][j] == -1 or g[i][j] == p[i] for i in range(n))]
                if not cand:
                    return
                if len(cand) == 1:
                    for i in range(n):
                        if g[i][j] != cand[0][i]:
                            if g[i][j] != -1:
                                return
                            g[i][j] = cand[0][i]
                            changed = True
        best = None
        for i in range(n):
            cand = [p for p in rp[i] if all(g[i][j] == -1 or g[i][j] == p[j] for j in range(m))]
            if len(cand) > 1 and (best is None or len(cand) < len(best[0])):
                best = (cand, "r", i)
        for j in range(m):
            cand = [p for p in cp[j] if all(g[i][j] == -1 or g[i][j] == p[i] for i in range(n))]
            if len(cand) > 1 and (best is None or len(cand) < len(best[0])):
                best = (cand, "c", j)
        if best is None:
            solutions.append([row[:] for row in g])
            return
        cand, kind, idx = best
        for pattern in cand:
            nxt = [row[:] for row in g]
            if kind == "r":
                for j in range(m):
                    if nxt[idx][j] != -1 and nxt[idx][j] != pattern[j]:
                        break
                    nxt[idx][j] = pattern[j]
                else:
                    search(nxt)
            else:
                for i in range(n):
                    if nxt[i][idx] != -1 and nxt[i][idx] != pattern[i]:
                        break
                    nxt[i][idx] = pattern[i]
                else:
                    search(nxt)
            if len(solutions) >= cap:
                return

    search([[-1] * m for _ in range(n)])
    return solutions


def verify():
    assert len(PUZZLES) == 6
    assert [len(p) for p in PUZZLES] == [5, 5, 5, 5, 8, 8]
    for index, sol in enumerate(PUZZLES, 1):
        n = len(sol)
        assert all(len(row) == n for row in sol)
        rows = [clues(row) for row in sol]
        cols = [clues([sol[i][j] for i in range(n)]) for j in range(n)]
        sols = solve(rows, cols)
        assert len(sols) == 1, (index, len(sols))
        assert sols[0] == [list(r) for r in sol], (index, "solver found another grid")
    return {"puzzles": 6, "unique_solutions": 6}


def puzzle_svg(sol, cell=10.0):
    n = len(sol)
    rows = [clues(row) for row in sol]
    cols = [clues([sol[i][j] for i in range(n)]) for j in range(n)]
    left = max(len(c) for c in rows) * 4.3 + 4.0
    top = max(len(c) for c in cols) * 4.3 + 4.0
    width = left + n * cell + 3.0
    height = top + n * cell + 3.0
    out = [f'<svg class="pgrid" viewBox="0 0 {width:.1f} {height:.1f}" style="width:{width:.1f}mm;height:{height:.1f}mm" direction="ltr">']
    # top clues, bottom-aligned above each column
    for j, c in enumerate(cols):
        x = left + (j + 0.5) * cell
        for k, value in enumerate(c):
            y = top - 3.2 - (len(c) - 1 - k) * 4.3
            out.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="3.3" fill="#111">{value}</text>')
    # left clues, right-aligned before each row
    for i, c in enumerate(rows):
        y = top + (i + 0.62) * cell
        for k, value in enumerate(c):
            x = left - 2.0 - (len(c) - 1 - k) * 4.3
            out.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="3.3" fill="#111">{value}</text>')
    # grid
    for i in range(n + 1):
        x = left + i * cell
        out.append(f'<line x1="{x:.2f}" y1="{top:.2f}" x2="{x:.2f}" y2="{top + n * cell:.2f}" stroke="#111" stroke-width="{0.8 if i % 5 == 0 else 0.35}"/>')
    for j in range(n + 1):
        y = top + j * cell
        out.append(f'<line x1="{left:.2f}" y1="{y:.2f}" x2="{left + n * cell:.2f}" y2="{y:.2f}" stroke="#111" stroke-width="{0.8 if j % 5 == 0 else 0.35}"/>')
    out.append("</svg>")
    return "".join(out)


def answer_svg(sol, cell=3.0):
    n = len(sol)
    size = n * cell + 2
    out = [f'<svg class="ansgrid" viewBox="0 0 {size:.1f} {size:.1f}" style="width:{size:.1f}mm;height:{size:.1f}mm" direction="ltr">']
    for i in range(n):
        for j in range(n):
            if sol[i][j]:
                out.append(f'<rect x="{1 + j * cell:.2f}" y="{1 + i * cell:.2f}" width="{cell:.2f}" height="{cell:.2f}" fill="#111"/>')
    out.append(f'<rect x="1" y="1" width="{n * cell:.2f}" height="{n * cell:.2f}" fill="none" stroke="#111" stroke-width="0.35"/>')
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
h2{font-size:10.3pt;margin:0 0 1.2mm;font-weight:700}
.tips{border:0.7pt solid #555;border-inline-start:2mm solid #111;padding:2mm 2.6mm;margin-bottom:2.6mm}
.tips h2{margin-bottom:.8mm}
.tips ul{margin:0;padding-inline-start:4.6mm;font-size:8.5pt;line-height:1.32}
.puzzles{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:3mm;align-items:center;justify-items:center}
.big{flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:3mm}
.panel{text-align:center}
.pgrid{display:block;direction:ltr;margin:0 auto}
.caption{font-size:8pt;color:#444;margin-top:1mm}
.answers{margin-top:auto;border-top:1pt solid #111;padding-top:1.6mm}
.answers h2{margin-bottom:1.4mm}
.ansrow{display:flex;gap:5mm;align-items:flex-end;justify-content:center;direction:ltr}
.ansitem{text-align:center}
.ansgrid{display:block;direction:ltr;margin:0 auto}
.ansitem .n{font-size:7.6pt;font-weight:700;margin-top:.8mm}
footer{margin-top:1.8mm;border-top:.5pt solid #c9c9c9;padding-top:1.2mm;display:flex;justify-content:space-between;font-size:7.4pt;color:#555}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .tag{letter-spacing:0}
"""


def page1(t):
    panels = "".join(
        f'<div class="panel">{puzzle_svg(sol, 14.0)}<div class="caption"><bdi dir="ltr">{i} · 5 × 5</bdi></div></div>'
        for i, sol in enumerate(PUZZLES[:4], 1)
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['title'])}</h1><p class="lead">{escape(t['summary'])}</p><p class="meta">{escape(t['instructions'])}</p></div><div class="tag">{escape(t['tag_puzzles'])}</div></header>
    <section class="tips"><h2>{escape(t['tips_heading'])}</h2><ul><li>{escape(t['tip1'])}</li><li>{escape(t['tip2'])}</li><li>{escape(t['tip3'])}</li></ul></section>
    <div class="puzzles">{panels}</div>
    <footer><span>AwesomeA4 · CC0 1.0</span><span dir="ltr">1 / 2</span></footer>
  </section>"""


def page2(t):
    big = "".join(
        f'<div class="panel">{puzzle_svg(sol, 10.0)}<div class="caption"><bdi dir="ltr">{i} · 8 × 8</bdi></div></div>'
        for i, sol in enumerate(PUZZLES[4:], 5)
    )
    answers = "".join(
        f'<div class="ansitem">{answer_svg(sol)}<div class="n">{i}</div></div>'
        for i, sol in enumerate(PUZZLES, 1)
    )
    return f"""
  <section class="page">
    <header><div><h1>{escape(t['big_heading'])}</h1><p class="lead">{escape(t['summary'])}</p></div><div class="tag">{escape(t['tag_puzzles'])}</div></header>
    <div class="big">{big}</div>
    <section class="answers"><h2>{escape(t['answers_heading'])}</h2><div class="ansrow">{answers}</div></section>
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
