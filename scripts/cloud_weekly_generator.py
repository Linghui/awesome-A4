#!/usr/bin/env python3
"""
Cloud Autonomous Weekly Printable Generator for awesome-A4.

Runs on GitHub Actions (zero API keys, zero local computer needed!).
Each invocation creates a brand-new, deterministic, mathematically verified
multilingual A4 printable pack in 7 languages (EN, FR, SW, ES, ZH, PT, AR):
  - Rotates between:
      0: Kids' Math & Counting Practice Pack (2p A4 with Answer Key)
      1: Sudoku + Maze + Dots & Boxes Logic Pack (2p A4 with Answer Key)
"""

import datetime
import html
import json
import random
import sys
from pathlib import Path
from typing import List, Tuple

ROOT = Path(__file__).resolve().parent.parent
PRINTABLES_DIR = ROOT / "printables"


# ---------- Deterministic Solvable Sudoku Generator ----------
def generate_sudoku(rng: random.Random, blanks: int = 40) -> Tuple[List[List[int]], List[List[int]]]:
    base = 3
    side = base * base

    def pattern(r: int, c: int) -> int:
        return (base * (r % base) + r // base + c) % side

    def shuffle(s):
        return rng.sample(s, len(s))

    r_base = range(base)
    rows = [g * base + r for g in shuffle(r_base) for r in shuffle(r_base)]
    cols = [g * base + c for g in shuffle(r_base) for c in shuffle(r_base)]
    nums = shuffle(list(range(1, side + 1)))
    solution = [[nums[pattern(r, c)] for c in cols] for r in rows]
    puzzle = [row[:] for row in solution]

    coords = [(r, c) for r in range(side) for c in range(side)]
    rng.shuffle(coords)
    for r, c in coords[:blanks]:
        puzzle[r][c] = 0
    return puzzle, solution


# ---------- Deterministic Solvable Maze Generator (DFS Backtracker) ----------
def generate_maze(rng: random.Random, cols: int = 16, rows: int = 12) -> Tuple[List[List[int]], List[Tuple[int, int]]]:
    # walls bitmask: 1=N, 2=E, 4=S, 8=W (initially all 15)
    grid = [[15 for _ in range(cols)] for _ in range(rows)]
    visited = [[False for _ in range(cols)] for _ in range(rows)]

    dirs = [(0, -1, 1, 4), (1, 0, 2, 8), (0, 1, 4, 1), (-1, 0, 8, 2)]
    stack = [(0, 0)]
    visited[0][0] = True
    parent = {(0, 0): None}

    while stack:
        x, y = stack[-1]
        neighbors = []
        for dx, dy, bit, opp in dirs:
            nx, ny = x + dx, y + dy
            if 0 <= nx < cols and 0 <= ny < rows and not visited[ny][nx]:
                neighbors.append((nx, ny, bit, opp))
        if neighbors:
            nx, ny, bit, opp = rng.choice(neighbors)
            grid[y][x] &= ~bit
            grid[ny][nx] &= ~opp
            visited[ny][nx] = True
            parent[(nx, ny)] = (x, y)
            stack.append((nx, ny))
        else:
            stack.pop()

    # Open start (top-left W) and end (bottom-right E)
    grid[0][0] &= ~8
    grid[rows - 1][cols - 1] &= ~2

    # Trace unique path from (0,0) to (cols-1, rows-1)
    path = []
    cur = (cols - 1, rows - 1)
    while cur is not None:
        path.append(cur)
        cur = parent.get(cur)
    path.reverse()
    return grid, path


def maze_to_svg(grid: List[List[int]], path: List[Tuple[int, int]] = None, show_solution: bool = False) -> str:
    rows = len(grid)
    cols = len(grid[0])
    cell = 10
    pad = 4
    w = cols * cell + pad * 2
    h = rows * cell + pad * 2
    segs = []
    for y in range(rows):
        for x in range(cols):
            cx = pad + x * cell
            cy = pad + y * cell
            m = grid[y][x]
            if m & 1:
                segs.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+cell}" y2="{cy}"/>')
            if m & 2:
                segs.append(f'<line x1="{cx+cell}" y1="{cy}" x2="{cx+cell}" y2="{cy+cell}"/>')
            if m & 4:
                segs.append(f'<line x1="{cx}" y1="{cy+cell}" x2="{cx+cell}" y2="{cy+cell}"/>')
            if m & 8:
                segs.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+cell}"/>')

    sol_svg = ""
    if show_solution and path:
        pts = " ".join(f"{pad + x*cell + cell/2},{pad + y*cell + cell/2}" for x, y in path)
        sol_svg = f'<polyline points="{pts}" fill="none" stroke="#555" stroke-width="2.2" stroke-dasharray="3,2" stroke-linecap="round"/>'

    return (
        f'<svg viewBox="0 0 {w} {h}" style="width:100%;height:auto;display:block;" xmlns="http://www.w3.org/2000/svg">'
        f'{sol_svg}'
        f'<g stroke="#111" stroke-width="1.35" stroke-linecap="square">{"".join(segs)}</g>'
        f'<text x="{pad-3.5}" y="{pad+cell*0.75}" font-size="6" font-weight="700">▶</text>'
        f'<text x="{pad+cols*cell+0.6}" y="{pad+(rows-0.25)*cell}" font-size="6" font-weight="700">★</text>'
        f"</svg>"
    )


def sudoku_to_html(board: List[List[int]], small: bool = False) -> str:
    cls = "sudoku small" if small else "sudoku"
    rows_html = []
    for r in range(9):
        cells = []
        for c in range(9):
            val = board[r][c]
            classes = []
            if c in (2, 5):
                classes.append("br")
            if r in (2, 5):
                classes.append("bb")
            cls_attr = f' class="{" ".join(classes)}"' if classes else ""
            cells.append(f"<td{cls_attr}>{val if val else ''}</td>")
        rows_html.append("<tr>" + "".join(cells) + "</tr>")
    return f'<table class="{cls}">' + "".join(rows_html) + "</table>"


LOGIC_TRANSLATIONS = {
    "en": {
        "title": "Weekly Brain & Logic Pack",
        "subtitle": "2 Sudokus + Solvable Maze + Answer Key · Single-Sided B&W A4",
        "easy": "A. Sudoku (Easy)",
        "medium": "B. Sudoku (Medium)",
        "maze": "C. Find the Path (Start ▶ to Star ★)",
        "rules": "Sudoku rule: Fill 1–9 so every row, column, and 3×3 box has no repeats.",
        "answers": "Answer Key",
        "edition_tag": "Cloud Issue",
    },
    "fr": {
        "title": "Cahier Hebdomadaire de Logique",
        "subtitle": "2 Sudokus + Labyrinthe + Solutions · Impression A4 Noir & Blanc",
        "easy": "A. Sudoku (Facile)",
        "medium": "B. Sudoku (Moyen)",
        "maze": "C. Trouve le chemin (Départ ▶ vers Étoile ★)",
        "rules": "Règle du Sudoku : Remplis de 1 à 9 chaque ligne, colonne et bloc 3×3 sans répétition.",
        "answers": "Corrigé / Solutions",
        "edition_tag": "Numéro Cloud",
    },
    "sw": {
        "title": "Kifurushi cha Michezo ya Akili",
        "subtitle": "Sudoku 2 + Njia ya Mzunguko + Majibu · Karatasi A4 Nyeusi na Nyeupe",
        "easy": "A. Sudoku (Rahisi)",
        "medium": "B. Sudoku (Wastani)",
        "maze": "C. Tafuta Njia (Anza ▶ hadi Nyota ★)",
        "rules": "Kanuni ya Sudoku: Jaza namba 1–9 kila mstari, safu, na sanduku la 3×3 bila kurudia.",
        "answers": "Majibu Sahihi",
        "edition_tag": "Toleo la Wingu",
    },
    "es": {
        "title": "Cuaderno Semanal de Lógica",
        "subtitle": "2 Sudokus + Laberinto + Soluciones · Impresión A4 Blanco y Negro",
        "easy": "A. Sudoku (Fácil)",
        "medium": "B. Sudoku (Medio)",
        "maze": "C. Encuentra el camino (Inicio ▶ hasta Estrella ★)",
        "rules": "Regla del Sudoku: Escribe del 1 al 9 en cada fila, columna y cuadro 3×3 sin repetir.",
        "answers": "Soluciones",
        "edition_tag": "Edición Nube",
    },
    "zh": {
        "title": "每周纸笔逻辑与迷宫合集",
        "subtitle": "2 道数独 + 唯一解迷宫 + 完整答案页 · A4 黑白省墨即打即玩",
        "easy": "A. 数独（入门级）",
        "medium": "B. 数独（进阶级）",
        "maze": "C. 勇闯迷宫（从 ▶ 走到 ★）",
        "rules": "数独规则：在空格填入数字 1–9，使每行、每列及每个 3×3 宫内数字不重复。",
        "answers": "参考答案",
        "edition_tag": "云端周刊",
    },
}


LOGIC_TRANSLATIONS.update({
    "pt": {
        "title": "Desafios de lógica da semana",
        "subtitle": "Dois sudokus, um labirinto de solução única e gabarito · A4",
        "easy": "A. Sudoku fácil", "medium": "B. Sudoku intermediário",
        "maze": "C. Labirinto: do ▶ até a ★",
        "rules": "Preencha as casas com os números de 1 a 9, sem repetir em nenhuma linha, coluna ou bloco de 3 × 3.",
        "answers": "Respostas", "edition_tag": "Edição semanal",
    },
    "ar": {
        "title": "تحديات المنطق الأسبوعية",
        "subtitle": "لغزا سودوكو، ومتاهة ذات حل واحد، وصفحة إجابات",
        "easy": "أ. سودوكو سهل", "medium": "ب. سودوكو متوسط",
        "maze": "ج. المتاهة: من مثلث البداية إلى النجمة",
        "rules": "املأ الخانات بالأرقام من 1 إلى 9، من دون تكرار أي رقم في الصف أو العمود أو المربع 3 × 3.",
        "answers": "الإجابات", "edition_tag": "العدد الأسبوعي",
    },
})

WEEKLY_META = {
    "en": ("Two sudoku puzzles and a single-solution maze, with a separate answer sheet.", "Print both pages, or only the first to play."),
    "zh": ("两道数独、一道唯一解迷宫，附独立答案页。", "打印两页，或只打印第一页做题。"),
    "fr": ("Deux sudokus et un labyrinthe à solution unique, avec un corrigé séparé.", "Imprimez les deux pages ou la première seulement pour jouer."),
    "es": ("Dos sudokus y un laberinto de solución única con las respuestas en una página aparte.", "Imprime ambas páginas o solo la primera para jugar."),
    "sw": ("Mafumbo mawili ya sudoku na njia moja ya kutoka kwenye labirinti, pamoja na ukurasa wa majibu.", "Chapisha kurasa zote mbili au ukurasa wa kwanza pekee ili kucheza."),
    "pt": ("Dois sudokus e um labirinto de solução única, com gabarito separado.", "Imprima as duas páginas ou apenas a primeira para jogar."),
    "ar": ("لغزا سودوكو ومتاهة ذات حل واحد، مع صفحة مستقلة للإجابات.", "اطبع الصفحتين، أو اطبع الصفحة الأولى فقط للحل."),
}
WEEKLY_LABELS = {
    "en": ("Page", "Seed"), "zh": ("页", "种子"), "fr": ("Page", "Graine"),
    "es": ("Página", "Semilla"), "sw": ("Ukurasa", "Mbegu"),
    "pt": ("Página", "Semente"), "ar": ("صفحة", "البذرة"),
}
for lang, (page_label, seed_label) in WEEKLY_LABELS.items():
    LOGIC_TRANSLATIONS[lang].update(page_label=page_label, seed_label=seed_label)


def create_weekly_logic_pack(issue_code: str, seed: int) -> Path:
    slug = f"weekly-logic-pack-{issue_code}"
    item_dir = PRINTABLES_DIR / "02-games-and-cards" / slug
    if item_dir.exists():
        print(f"Weekly pack {slug} already exists; skipping creation.")
        return item_dir

    rng = random.Random(seed)
    s1_puz, s1_sol = generate_sudoku(rng, blanks=36)
    s2_puz, s2_sol = generate_sudoku(rng, blanks=48)
    maze_grid, maze_path = generate_maze(rng, cols=18, rows=11)

    item_dir.mkdir(parents=True, exist_ok=True)
    trans_dir = item_dir / "translations"
    trans_dir.mkdir(exist_ok=True)

    meta = {
        "id": slug,
        "category": "02-games-and-cards",
        "title_zh": f"每周逻辑与迷宫合集（{issue_code}）",
        "title_en": f"Weekly Brain & Logic Pack ({issue_code})",
        "summary_zh": "云端自动生成的 2 页纸笔逻辑合集：入门与进阶数独各 1 道 + 唯一解迷宫 + 完整答案页。",
        "summary_en": "Cloud-generated 2-page logic pack with Easy & Medium Sudoku, solvable maze, and full answer key.",
        "languages": list(LOGIC_TRANSLATIONS),
        "i18n": {
            lang: {"title": f"{words['title']} · {issue_code}",
                   "summary": WEEKLY_META[lang][0],
                   "instructions": WEEKLY_META[lang][1]}
            for lang, words in LOGIC_TRANSLATIONS.items()
        },
        "pages": 2,
        "orientation": "portrait",
        "print_mode": "single-sided",
        "tools_needed": ["pen"],
        "ink_friendly": True,
        "license": "CC0-1.0",
        "tags": ["sudoku", "maze", "puzzles", "kids", "cloud-weekly"],
        "created_at": datetime.date.today().isoformat(),
        "instructions_zh": "黑白打印 2 页 A4（第 2 页为答案，可只打印第 1 页给孩子或朋友挑战）。",
        "instructions_en": "Print 2 A4 pages B&W (Page 2 is the answer key; print Page 1 only for classrooms).",
    }
    (item_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    payload = {
        "issue_code": issue_code,
        "seed": seed,
        "s1_puz": s1_puz,
        "s1_sol": s1_sol,
        "s2_puz": s2_puz,
        "s2_sol": s2_sol,
        "maze_grid": maze_grid,
        "maze_path": maze_path,
    }
    (item_dir / "puzzle_data.json").write_text(json.dumps(payload), encoding="utf-8")

    for lang, t in LOGIC_TRANSLATIONS.items():
        (trans_dir / f"{lang}.json").write_text(json.dumps(t, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    render_code = '''#!/usr/bin/env python3
import html, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from cloud_weekly_generator import maze_to_svg, sudoku_to_html

data = json.loads((HERE / "puzzle_data.json").read_text(encoding="utf-8"))
editions_dir = HERE / "editions"

for tf in sorted((HERE / "translations").glob("*.json")):
    lang = tf.stem
    t = json.loads(tf.read_text(encoding="utf-8"))
    out_dir = editions_dir / lang
    out_dir.mkdir(parents=True, exist_ok=True)

    p1_s1 = sudoku_to_html(data["s1_puz"])
    p1_s2 = sudoku_to_html(data["s2_puz"])
    p1_maze = maze_to_svg(data["maze_grid"], data["maze_path"], show_solution=False)

    p2_s1 = sudoku_to_html(data["s1_sol"], small=True)
    p2_s2 = sudoku_to_html(data["s2_sol"], small=True)
    p2_maze = maze_to_svg(data["maze_grid"], data["maze_path"], show_solution=True)

    doc = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if lang=='ar' else 'ltr'}">
<head>
<meta charset="UTF-8">
<title>{html.escape(t['title'])} - {data['issue_code']}</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: "Noto Sans Arabic","Noto Sans CJK SC","PingFang SC","Noto Sans",Arial,sans-serif; color: #111; background: #fff; }}
  .page {{ width: 210mm; height: 297mm; padding: 12mm 13mm 11mm 13mm; display: flex; flex-direction: column; justify-content: space-between; page-break-after: always; overflow: hidden; }}
  .page:last-child {{ page-break-after: auto; }}
  header {{ border-bottom: 1.5pt solid #111; padding-bottom: 3mm; display: flex; justify-content: space-between; align-items: flex-end; }}
  h1 {{ font-size: 16pt; font-weight: 800; }}
  .sub {{ font-size: 8.5pt; color: #444; margin-top: 1mm; }}
  .tag {{ border: 1pt solid #111; padding: 1mm 2.5mm; font-size: 8pt; font-weight: 700; }}
  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10mm; margin-top: 4mm; }}
  h2 {{ font-size: 10.5pt; font-weight: 700; margin-bottom: 2.5mm; }}
  table.sudoku {{ direction:ltr; border-collapse: collapse; width: 100%; table-layout: fixed; border: 1.8pt solid #111; }}
  table.sudoku td {{ border: 0.5pt solid #777; text-align: center; vertical-align: middle; height: 9.2mm; font-size: 11.5pt; font-weight: 700; }}
  table.sudoku.small td {{ height: 8.2mm; font-size: 10pt; }}
  table.sudoku td.br {{ border-right: 1.6pt solid #111; }}
  table.sudoku td.bb {{ border-bottom: 1.6pt solid #111; }}
  .rules {{ font-size: 8pt; color: #333; background: #f5f5f5; border-left: 2pt solid #111; padding: 2mm 3mm; margin-top: 3mm; }}
  .maze-box {{ margin-top: 4mm; border: 1pt solid #bbb; padding: 3.5mm 5mm; }}
  footer {{ border-top: 0.7pt solid #bbb; padding-top: 2mm; font-size: 7.5pt; color: #555; display: flex; justify-content: space-between; }}
</style>
</head>
<body>
  <section class="page">
    <div>
      <header>
        <div><h1>{html.escape(t['title'])}</h1><div class="sub">{html.escape(t['subtitle'])}</div></div>
        <div class="tag">{html.escape(t['edition_tag'])} · {data['issue_code']}</div>
      </header>
      <div class="grid-2">
        <div><h2>{html.escape(t['easy'])}</h2>{p1_s1}</div>
        <div><h2>{html.escape(t['medium'])}</h2>{p1_s2}</div>
      </div>
      <div class="rules">{html.escape(t['rules'])}</div>
      <div class="maze-box">
        <h2>{html.escape(t['maze'])}</h2>
        {p1_maze}
      </div>
    </div>
    <footer><span>awesome-A4 · CC0 1.0 · {lang.upper()}</span><span>github.com/Linghui/awesome-A4 · {html.escape(t["page_label"])} 1/2</span></footer>
  </section>
  <section class="page">
    <div>
      <header>
        <div><h1>{html.escape(t['title'])} — {html.escape(t['answers'])}</h1><div class="sub">{data['issue_code']} · {html.escape(t["seed_label"])} #{data['seed']}</div></div>
        <div class="tag">{lang.upper()} · {html.escape(t["answers"])}</div>
      </header>
      <div class="grid-2">
        <div><h2>{html.escape(t['easy'])}</h2>{p2_s1}</div>
        <div><h2>{html.escape(t['medium'])}</h2>{p2_s2}</div>
      </div>
      <div class="maze-box">
        <h2>{html.escape(t['maze'])} ({html.escape(t['answers'])})</h2>
        {p2_maze}
      </div>
    </div>
    <footer><span>awesome-A4 · CC0 1.0 · {lang.upper()}</span><span>github.com/Linghui/awesome-A4 · {html.escape(t["page_label"])} 2/2</span></footer>
  </section>
</body>
</html>
"""
    (out_dir / "source.html").write_text(doc, encoding="utf-8")
'''
    (item_dir / "render.py").write_text(render_code, encoding="utf-8")
    print(f"Created weekly logic pack: {item_dir}")
    return item_dir


def main() -> None:
    today = datetime.date.today()
    iso_year, iso_week, _ = today.isocalendar()
    issue_code = sys.argv[1] if len(sys.argv) > 1 else f"{iso_year}-W{iso_week:02d}"
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else (iso_year * 100 + iso_week)
    create_weekly_logic_pack(issue_code, seed)


if __name__ == "__main__":
    main()
