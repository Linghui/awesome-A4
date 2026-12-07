#!/usr/bin/env python3
"""Render the four-page pentomino puzzle pack in seven languages."""
from html import escape as e
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "puzzles.json").read_text(encoding="utf-8"))

PIECES = {
    "F": [(1, 0), (2, 0), (0, 1), (1, 1), (1, 2)],
    "I": [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)],
    "L": [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3)],
    "P": [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)],
    "N": [(2, 0), (3, 0), (0, 1), (1, 1), (2, 1)],
    "T": [(0, 0), (1, 0), (2, 0), (1, 1), (1, 2)],
    "U": [(0, 0), (2, 0), (0, 1), (1, 1), (2, 1)],
    "V": [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)],
    "W": [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)],
    "X": [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)],
    "Y": [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3)],
    "Z": [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2)],
}
ORDER = ["F", "I", "L", "P", "N", "T", "U", "V", "W", "X", "Y", "Z"]
PUZZLE_ORDER = [
    "6x10 rectangle",
    "5x12 rectangle",
    "8x8 with four corner notches",
    "8x8 with 2x2 centre hole",
    "staircase",
    "4x15 rectangle",
]

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff;color:#111}
.page{width:210mm;height:297mm;padding:12mm 13mm 12mm;position:relative;overflow:hidden;page-break-after:always;
  font-family:'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',sans-serif;font-size:10.5pt;line-height:1.35}
.page:last-child{page-break-after:auto}
h1{font-weight:600;font-size:21pt;line-height:1.15;margin:0 0 2.5mm}
.lead{font-size:11.5pt;margin:0 0 2.5mm}
h2{font-weight:600;font-size:13.5pt;margin:4mm 0 2mm}
h3{font-weight:600;font-size:10.5pt;margin:0 0 1.5mm;text-align:center}
p{margin:0 0 2mm}
.meta{font-size:9.5pt;color:#333}
.note{font-size:9.5pt;color:#333}
.check{display:flex;align-items:center;gap:3mm;margin:4mm 0 2mm;font-size:9pt}
.pieces{display:flex;flex-wrap:wrap;gap:6mm 7mm;align-items:flex-end;margin-top:3mm}
.piece{text-align:center}
.piece svg,.puzzle svg{display:block}
.piece .plabel{font-size:8.5pt;margin-top:1mm}
.rule{border:.3mm solid #555;border-radius:1.5mm;padding:2.5mm 3mm;margin-top:5mm;font-size:9.5pt}
.tip{font-size:9pt;color:#333;margin-top:2.5mm}
.puzzle{margin:0 auto 5.5mm;width:max-content;max-width:100%;page-break-inside:avoid}
.answers{display:flex;gap:8mm;margin-top:3mm}
.col{flex:1}
.solbox{margin:0 0 5mm;page-break-inside:avoid}
.solbox h3{text-align:start}
.foot{position:absolute;bottom:8mm;inset-inline:13mm;border-top:.25mm solid #999;padding-top:1.5mm;
  display:flex;justify-content:space-between;font-size:8pt;color:#333}
html[lang=ar] .page{font-family:'Noto Sans Arabic','Noto Sans',sans-serif}
html[lang=ar] h1,html[lang=ar] h2{font-weight:500}
html[lang=zh] h1,html[lang=zh] h2{font-weight:500}
"""


def cells_box(cells):
    xs = [c[0] for c in cells]
    ys = [c[1] for c in cells]
    return min(xs), min(ys), max(xs), max(ys)


def boundary(cells):
    have = set(cells)
    edges = []
    for x, y in have:
        if (x, y - 1) not in have:
            edges.append((x, y, x + 1, y))
        if (x, y + 1) not in have:
            edges.append((x, y + 1, x + 1, y + 1))
        if (x - 1, y) not in have:
            edges.append((x, y, x, y + 1))
        if (x + 1, y) not in have:
            edges.append((x + 1, y, x + 1, y + 1))
    return edges


def fig(cells, unit, label, thick=0.55, thin=0.12, letters=None):
    mnx, mny, mxx, mxy = cells_box(cells)
    w = (mxx - mnx + 1) * unit
    h = (mxy - mny + 1) * unit
    out = []
    for x, y in sorted(cells):
        out.append(
            f'<rect x="{(x-mnx)*unit:.3f}" y="{(y-mny)*unit:.3f}" width="{unit}" height="{unit}" '
            f'fill="none" stroke="#c9c9c9" stroke-width="{thin}"/>'
        )
    for x1, y1, x2, y2 in boundary(cells):
        out.append(
            f'<path d="M{(x1-mnx)*unit:.3f} {(y1-mny)*unit:.3f}L{(x2-mnx)*unit:.3f} {(y2-mny)*unit:.3f}" '
            f'fill="none" stroke="#111" stroke-width="{thick}" stroke-linecap="square"/>'
        )
    if letters:
        for name, (px, py) in letters.items():
            out.append(
                f'<text x="{((px-mnx)+0.5)*unit:.3f}" y="{((py-mny)+0.5)*unit:.3f}" '
                f'font-size="{unit*0.52:.3f}" text-anchor="middle" dominant-baseline="central" fill="#111">{name}</text>'
            )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}mm" height="{h:.3f}mm" '
            f'viewBox="0 0 {w:.3f} {h:.3f}" role="img" aria-label="{e(label)}">{"".join(out)}</svg>')


def piece_fig(name):
    return fig(PIECES[name], 10, f"Pentomino {name}", letters={name: PIECES[name][0]})


def puzzle_fig(key, unit=10):
    d = DATA[key]
    return fig([tuple(c) for c in d["cells"]], unit, f"Puzzle outline: {key}")


def solution_fig(key, unit=5):
    d = DATA[key]
    cells = [tuple(c) for c in d["cells"]]
    pieces = {name: [tuple(c) for c in places] for name, places in d["solution"].items()}
    all_edges = []
    letters = {}
    for name, places in pieces.items():
        all_edges.extend((x1, y1, x2, y2, name) for x1, y1, x2, y2 in boundary(places))
        xs = sorted({x for x, y in places})
        ys = sorted({y for x, y in places})
        letters[name] = (xs[0], ys[0])
    mnx, mny, mxx, mxy = cells_box(cells)
    w = (mxx - mnx + 1) * unit
    h = (mxy - mny + 1) * unit
    out = []
    for x, y in sorted(cells):
        out.append(
            f'<rect x="{(x-mnx)*unit:.3f}" y="{(y-mny)*unit:.3f}" width="{unit}" height="{unit}" '
            f'fill="none" stroke="#dedede" stroke-width="0.1"/>'
        )
    for x1, y1, x2, y2, name in all_edges:
        out.append(
            f'<path d="M{(x1-mnx)*unit:.3f} {(y1-mny)*unit:.3f}L{(x2-mnx)*unit:.3f} {(y2-mny)*unit:.3f}" '
            f'fill="none" stroke="#222" stroke-width="0.3" stroke-linecap="square"/>'
        )
    for name, (x, y) in letters.items():
        out.append(
            f'<text x="{((x-mnx)+0.5)*unit:.3f}" y="{((y-mny)+0.5)*unit:.3f}" '
            f'font-size="{unit*0.55:.3f}" text-anchor="middle" dominant-baseline="central" fill="#111">{name}</text>'
        )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.3f}mm" height="{h:.3f}mm" '
            f'viewBox="0 0 {w:.3f} {h:.3f}" role="img" aria-label="Solution for {e(key)}">{"".join(out)}</svg>')


def check_square(t):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="10mm" height="10mm" viewBox="0 0 10 10" '
            'role="img" aria-label="1 cm check square"><rect x="0.3" y="0.3" width="9.4" height="9.4" '
            'fill="none" stroke="#111" stroke-width="0.4"/></svg>')


def page(inner, t, number):
    return (f'<section class="page">{inner}'
            f'<footer class="foot"><span>{e(t["credit"])}</span><span dir="ltr">{number} / 4</span></footer>'
            f'</section>')


def render(t, lang):
    rtl = lang == "ar"
    p1 = (
        f'<h1>{e(t["title"])}</h1><p class="lead">{e(t["summary"])}</p>'
        f'<p class="meta">{e(t["instructions"])}</p>'
        f'<div class="check">{check_square(t)}<span>{e(t["scale_check"])}</span></div>'
        f'<h2>{e(t["p1_title"])}</h2><p class="note">{e(t["p1_note"])}</p>'
        '<div class="pieces">' + "".join(
            f'<div class="piece">{piece_fig(n)}<div class="plabel">{n}</div></div>' for n in ORDER
        ) + '</div>'
        f'<div class="rule">{e(t["rule"])}</div><p class="tip">{e(t["tip"])}</p>'
    )
    def puzzle_block(index):
        key = PUZZLE_ORDER[index]
        return (f'<div class="puzzle"><h3>{e(t["puzzle"])} {index+1}</h3>'
                f'{puzzle_fig(key)}</div>')
    p2 = f'<h2>{e(t["p2_title"])}</h2><p class="note">{e(t["square_note"])}</p>' + "".join(puzzle_block(i) for i in range(3))
    p3 = f'<h2>{e(t["p3_title"])}</h2><p class="note">{e(t["square_note"])}</p>' + "".join(puzzle_block(i) for i in range(3, 6))
    cols = [
        "".join(f'<div class="solbox"><h3>{e(t["puzzle"])} {i+1}</h3>{solution_fig(PUZZLE_ORDER[i])}</div>'
                for i in half) for half in (range(3), range(3, 6))
    ]
    p4 = (f'<h2>{e(t["p4_title"])}</h2><p class="note">{e(t["answer_note"])}</p>'
          f'<div class="answers"><div class="col">{cols[0]}</div><div class="col">{cols[1]}</div></div>')
    html = (f'<!doctype html><html lang="{lang}" dir="{"rtl" if rtl else "ltr"}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(t["title"])}</title>'
            f'<style>{CSS}</style></head><body>'
            + page(p1, t, 1) + page(p2, t, 2) + page(p3, t, 3) + page(p4, t, 4)
            + '</body></html>')
    out = ROOT / "editions" / lang
    out.mkdir(parents=True, exist_ok=True)
    (out / "source.html").write_text(html, encoding="utf-8")


def norm(cells):
    mx = min(x for x, y in cells)
    my = min(y for x, y in cells)
    return tuple(sorted((x - mx, y - my) for x, y in cells))


def variants(cells):
    out = set()
    for flip in (1, -1):
        c = [(flip * x, y) for x, y in cells]
        for _ in range(4):
            out.add(norm(c))
            c = [(y, -x) for x, y in c]
    return out


def verify():
    covered = 0
    for key in PUZZLE_ORDER:
        d = DATA[key]
        target = {tuple(c) for c in d["cells"]}
        got = set()
        assert set(d["solution"]) == set(PIECES), f"{key}: wrong pieces"
        for name, places in d["solution"].items():
            places = [tuple(c) for c in places]
            assert len(places) == 5, f"{key}: {name} needs five cells"
            assert norm(places) in variants(PIECES[name]), f"{key}: {name} has wrong shape"
            for c in places:
                assert c not in got, f"{key}: overlap at {c}"
                got.add(c)
        assert got == target, f"{key}: cells do not match outline"
        covered += len(target)
    assert covered == 6 * 60


if __name__ == "__main__":
    verify()
    for f in sorted((ROOT / "translations").glob("*.json")):
        render(json.loads(f.read_text(encoding="utf-8")), f.stem)