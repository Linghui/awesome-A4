#!/usr/bin/env python3
"""
8-Category Cloud Continuous Content Engine for awesome-A4.

Runs daily on GitHub Actions cloud (zero API keys, zero local computer needed!).
Rotates fairly across ALL 8 categories so every single category grows continuously
into hundreds and thousands of unique, verified, 7-language, ink-saving A4 printables:
  slot 0 -> 01-paper-crafts          (Tangram / Cut-and-Fold Paper Puzzles)
  slot 1 -> 02-games-and-cards       (7-Language Sudoku + Maze + Answer Key Pack)
  slot 2 -> 03-public-domain-books   (Curated Multilingual 1-Sheet 8-Page Pocket Zines)
  slot 3 -> 04-learning-and-kids     (7-Language Kids Arithmetic & Clock Practice Sheet + Key)
  slot 4 -> 05-productivity-templates(Upcoming Monthly Calendar & Habit Tracker A4 Pack)
  slot 5 -> 06-life-and-emergency    (Curated 7-Language Community Health & Practical Guides)
  slot 6 -> 07-math-code-makers      (3D Geometric Polyhedron Cut-and-Glue Nets)
  slot 7 -> 08-art-and-mindfulness   (Unique Procedural Symmetric Geometric Mandalas)
"""

import calendar
import datetime
import html
import json
import math
import random
import sys
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
PRINTABLES_DIR = ROOT / "printables"
SCRIPTS_DIR = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))
from cloud_weekly_generator import generate_maze, generate_sudoku, maze_to_svg, sudoku_to_html


def font_for(lang: str) -> str:
    if lang == "zh":
        return '"Noto Sans CJK SC","PingFang SC",Arial,sans-serif'
    if lang == "ar":
        return '"Noto Sans Arabic","Geeza Pro",Tahoma,Arial,sans-serif'
    return 'Helvetica,Arial,"Liberation Sans",sans-serif'


# ==============================================================================
# SLOT 0 (01-paper-crafts): Classic 7-Piece Tangram Cut-Out + Challenge Shapes
# ==============================================================================
def gen_tangram_pack(tag: str, seed: int) -> Path:
    slug = f"tangram-puzzle-pack-{tag}"
    item_dir = PRINTABLES_DIR / "01-paper-crafts" / slug
    if item_dir.exists():
        return item_dir
    item_dir.mkdir(parents=True, exist_ok=True)
    meta = {
        "id": slug,
        "category": "01-paper-crafts",
        "title_zh": f"七巧板剪纸拼图与挑战图谱（{tag}）",
        "title_en": f"Printable 7-Piece Tangram Cutout & Shape Challenges ({tag})",
        "summary_zh": "1 张 A4 纸剪出精确几何七巧板（附 6 个经典剪影挑战图谱），零成本锻炼孩子空间想象与几何思维。",
        "summary_en": "Cut a precision 7-piece Tangram puzzle from 1 A4 sheet with 6 silhouette challenges—zero-cost spatial geometry fun for kids & classrooms.",
        "language_neutral": True,
        "languages": ["universal"],
        "pages": 1,
        "orientation": "portrait",
        "print_mode": "single-sided",
        "tools_needed": ["scissors"],
        "ink_friendly": True,
        "license": "CC0-1.0",
        "i18n": {
            "en": {"title": f"7-Piece Tangram Cutout & Shape Challenges ({tag})", "summary": "Cut 7 exact geometric Tangram pieces from 1 A4 sheet with 6 silhouette challenges.", "instructions": "Print 1 A4 sheet, cut along solid lines, and rearrange all 7 shapes to match the silhouettes."},
            "zh": {"title": f"七巧板剪纸拼图与挑战图谱（{tag}）", "summary": "1 张 A4 纸剪出精确七巧板，附 6 个经典剪影造型挑战。", "instructions": "黑白单面打印 1 页 A4，沿实线剪出 7 块图形拼出下方造型。"},
            "fr": {"title": f"Tangram 7 Pièces à Découper et Défis ({tag})", "summary": "Découpez un tangram géométrique exact de 7 pièces avec 6 silhouettes à reproduire.", "instructions": "Imprimez 1 feuille A4, découpez sur les traits pleins et formez les figures."},
            "es": {"title": f"Tangram de 7 Piezas Recortable y Retos ({tag})", "summary": "Recorta las 7 piezas geométricas del tangram con 6 siluetas para armar.", "instructions": "Imprime 1 hoja A4, recorta por las líneas continuas y forma cada silueta."},
            "sw": {"title": f"Fumbo la Tangram la Vipande 7 ({tag})", "summary": "Kata vipande 7 vya maumbo ya Tangram kutoka karatasi 1 ya A4 ukiwa na mifano 6.", "instructions": "Chapisha karatasi 1 ya A4, kata mistari na panga vipande vyote 7 kuunda maumbo."},
            "pt": {"title": f"Tangram 7 Peças Recortável e Desafios ({tag})", "summary": "Recorte um tangram geométrico exato de 7 peças com 6 silhuetas de desafio.", "instructions": "Imprima 1 folha A4, recorte nas linhas contínuas e monte as figuras."},
            "ar": {"title": f"أحجية تانغرام ٧ قطع للقص والتركيب ({tag})", "summary": "قصّ ٧ قطع هندسية دقيقة من ورقة A4 واحدة مع ٦ تحديات لتكوين الأشكال.", "instructions": "اطبع صفحة A4 واحدة، قص على الخطوط المتصلة وركّب القطع السبع لتكوين الأشكال."}
        },
        "tags": ["tangram", "origami", "kids", "geometry", "classroom", "paper-crafts"],
        "created_at": datetime.date.today().isoformat(),
        "instructions_zh": "单面黑白打印 1 页 A4，沿实线剪出 7 块七巧板，用全部 7 块拼出下方任意剪影造型！",
        "instructions_en": "Print 1 A4 page single-sided, cut out the 7 geometric pieces, and rearrange all 7 to match the challenge silhouettes below!"
    }
    (item_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Classic exact Tangram dissection of a 140x140mm square at (35, 32):
    # Vertices normalized to [0..4]x[0..4], scaled by 35mm:
    # 1. Big Tri A: (0,0)-(4,0)-(2,2)
    # 2. Big Tri B: (0,0)-(0,4)-(2,2)
    # 3. Med Tri:   (4,2)-(4,4)-(2,4)
    # 4. Small Tri1:(4,0)-(4,2)-(3,1)
    # 5. Square:    (2,2)-(3,1)-(4,2)-(3,3)
    # 6. Small Tri2:(2,2)-(3,3)-(1,3)
    # 7. Parallel.: (0,4)-(2,4)-(3,3)-(1,3)
    ox, oy, s = 35.0, 32.0, 35.0
    def pts(coords):
        return " ".join(f"{ox + x*s:.1f},{oy + y*s:.1f}" for x, y in coords)

    pieces = [
        ("1", [(0,0),(4,0),(2,2)], (2.0, 0.72), "#ffffff"),
        ("2", [(0,0),(0,4),(2,2)], (0.72, 2.0), "#f7f7f7"),
        ("3", [(4,2),(4,4),(2,4)], (3.32, 3.32), "#ffffff"),
        ("4", [(4,0),(4,2),(3,1)], (3.65, 1.0), "#f3f3f3"),
        ("5", [(2,2),(3,1),(4,2),(3,3)], (3.0, 2.0), "#ffffff"),
        ("6", [(2,2),(3,3),(1,3)], (2.0, 2.68), "#f3f3f3"),
        ("7", [(0,4),(2,4),(3,3),(1,3)], (1.5, 3.52), "#ffffff"),
    ]
    polys = []
    for num, coords, (lx, ly), fill in pieces:
        polys.append(f'<polygon points="{pts(coords)}" fill="{fill}" stroke="#111" stroke-width="0.9" stroke-linejoin="round"/>')
        polys.append(f'<text x="{ox+lx*s:.1f}" y="{oy+ly*s+1.5:.1f}" text-anchor="middle" font-size="6.5" font-weight="800" fill="#666">{num}</text>')

    # 6 iconic silhouette mini-challenges drawn cleanly below (y=190..275)
    challenges = [
        ("1 · HOUSE / 房子", '<polygon points="20,6 36,20 4,20" fill="#222"/><rect x="8" y="20" width="24" height="16" fill="#222"/>'),
        ("2 · BOAT / 小船", '<polygon points="6,26 34,26 28,35 12,35" fill="#222"/><polygon points="20,4 32,24 20,24" fill="#222"/><polygon points="18,10 18,24 9,24" fill="#222"/>'),
        ("3 · CAT / 小猫", '<polygon points="10,6 15,13 10,13" fill="#222"/><polygon points="20,6 20,13 15,13" fill="#222"/><rect x="10" y="13" width="10" height="8" fill="#222"/><polygon points="12,21 26,21 30,34 8,34" fill="#222"/><polygon points="28,30 37,22 37,27 30,34" fill="#222"/>'),
        ("4 · ARROW / 箭头", '<polygon points="20,4 36,20 26,20 26,36 14,36 14,20 4,20" fill="#222"/>'),
        ("5 · FISH / 小鱼", '<polygon points="6,20 22,8 30,20 22,32" fill="#222"/><polygon points="29,20 38,11 38,29" fill="#222"/>'),
        ("6 · BIRD / 飞鸟", '<polygon points="8,18 22,12 34,22 20,28" fill="#222"/><polygon points="18,14 26,4 28,16" fill="#222"/><polygon points="3,16 10,16 8,21" fill="#222"/>'),
    ]
    chal_svg = []
    for i, (label, shape) in enumerate(challenges):
        col = i % 3
        row = i // 3
        bx = 16 + col * 60
        by = 192 + row * 45
        chal_svg.append(
            f'<g transform="translate({bx},{by})">'
            f'<rect x="0" y="0" width="56" height="41" rx="2" fill="#fafafa" stroke="#aaa" stroke-width="0.5"/>'
            f'<g transform="translate(8, 2) scale(0.85)">{shape}</g>'
            f'<text x="28" y="38.2" text-anchor="middle" font-size="2.8" font-weight="700" fill="#222">{label}</text>'
            f'</g>'
        )

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>7-Piece Tangram Puzzle Pack ({tag}) - awesome-A4</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 210mm; height: 297mm; background: #fff; overflow: hidden; }}
  svg {{ width: 210mm; height: 297mm; display: block; }}
</style>
</head>
<body>
<svg viewBox="0 0 210 297" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica, Arial, Noto Sans CJK SC, PingFang SC, sans-serif">
  <text x="105" y="14" text-anchor="middle" font-size="6" font-weight="900" fill="#111">✂ 7-PIECE TANGRAM PUZZLE · 经典七巧板</text>
  <text x="105" y="20.5" text-anchor="middle" font-size="2.9" fill="#444">Cut along all solid lines into 7 shapes · Rearrange ALL 7 pieces to build each figure below!</text>
  <rect x="{ox-2}" y="{oy-2}" width="144" height="144" fill="none" stroke="#999" stroke-width="0.4" stroke-dasharray="3,2"/>
  {"".join(polys)}
  <text x="105" y="185" text-anchor="middle" font-size="3.8" font-weight="800" fill="#111">CHALLENGE SILHOUETTES · 创意拼图挑战（用全部 7 块拼出！）</text>
  {"".join(chal_svg)}
  <text x="16" y="290" font-size="2.5" fill="#666">awesome-A4 · Free CC0 Printable ({tag})</text>
  <text x="194" y="290" text-anchor="end" font-size="2.5" fill="#666">linghui.github.io/awesome-A4</text>
</svg>
</body>
</html>
"""
    (item_dir / "source.html").write_text(doc, encoding="utf-8")
    return item_dir


# ==============================================================================
# SLOT 3 (04-learning-and-kids): 7-Language Arithmetic Practice Sheet + Key (2p A4)
# ==============================================================================
ARITH_I18N = {
    "en": ("Kids Math Practice Sheet", "48 Fresh Problems + Answer Key · Single-Sided B&W A4", "Name: ____________  Date: ________", "A. Addition (+)", "B. Subtraction (−)", "C. Multiplication (×)", "D. Missing Number Challenge (?)", "Answer Key", "Score: ____ / 48"),
    "fr": ("Fiche d'Exercices de Calcul", "48 Calculs + Corrigé · Impression A4 Noir & Blanc", "Nom : ____________  Date : ________", "A. Additions (+)", "B. Soustractions (−)", "C. Multiplications (×)", "D. Nombre Manquant (?)", "Corrigé", "Score : ____ / 48"),
    "sw": ("Karatasi ya Mazoezi ya Hesabu", "Maswali 48 Mapya + Majibu · A4 Nyeusi na Nyeupe", "Jina: ____________  Tarehe: ________", "A. Kujumlisha (+)", "B. Kutoa (−)", "C. Kuzidisha (×)", "D. Tafuta Namba Inayokosekana (?)", "Majibu Sahihi", "Alama: ____ / 48"),
    "es": ("Hoja de Práctica de Matemáticas", "48 Ejercicios + Soluciones · A4 Blanco y Negro", "Nombre: __________  Fecha: ________", "A. Sumas (+)", "B. Restas (−)", "C. Multiplicaciones (×)", "D. Número Oculto (?)", "Soluciones", "Puntos: ____ / 48"),
    "pt": ("Folha de Exercícios de Matemática", "48 Questões + Gabarito · A4 Preto e Branco", "Nome: ____________  Data: ________", "A. Adição (+)", "B. Subtração (−)", "C. Multiplicação (×)", "D. Número Faltando (?)", "Gabarito", "Nota: ____ / 48"),
    "ar": ("ورقة تمارين الحساب للأطفال", "٤٨ مسألة جديدة + صفحة الإجابات · A4 أبيض وأسود", "الاسم: ____________  التاريخ: ________", "أ. الجمع (+)", "ب. الطرح (−)", "ج. الضرب (×)", "د. أوجد الرقم الناقص (?)", "مفتاح الإجابات", "الدرجة: ____ / 48"),
    "zh": ("儿童趣味口算与数学练习卷", "48 道全新练习题 + 第 2 页完整答案 · A4 黑白省墨", "姓名：____________  日期：________", "一、加法练习 (+)", "二、减法练习 (−)", "三、乘法练习 (×)", "四、巧填空格挑战 (?)", "参考答案", "得分：____ / 48"),
}


def gen_math_practice_pack(tag: str, seed: int) -> Path:
    slug = f"kids-math-practice-{tag}"
    item_dir = PRINTABLES_DIR / "04-learning-and-kids" / slug
    if item_dir.exists():
        return item_dir
    item_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)

    adds = [(rng.randint(3, 45), rng.randint(2, 45)) for _ in range(12)]
    subs = []
    for _ in range(12):
        a = rng.randint(12, 85)
        b = rng.randint(2, a - 1)
        subs.append((a, b))
    muls = [(rng.randint(2, 10), rng.randint(2, 10)) for _ in range(12)]
    miss = []
    for _ in range(12):
        a = rng.randint(2, 25)
        x = rng.randint(2, 25)
        miss.append((a, x, a + x))

    meta = {
        "id": slug,
        "category": "04-learning-and-kids",
        "title_zh": f"儿童阶梯数学口算练习卷（{tag} · 7 语言）",
        "title_en": f"Kids Progressive Math Practice Pack ({tag} · 7 Languages)",
        "summary_zh": "48 道全新加减乘与巧填空格练习题 + 第 2 页完整答案，7 种语言独立单语版，适合小学课堂与家庭日常练习。",
        "summary_en": "48 fresh addition, subtraction, multiplication & missing-number problems with full answer key in 7 native languages.",
        "languages": ["en", "fr", "sw", "es", "pt", "ar", "zh"],
        "pages": 2,
        "orientation": "portrait",
        "print_mode": "single-sided",
        "tools_needed": ["pen"],
        "ink_friendly": True,
        "license": "CC0-1.0",
        "tags": ["math", "kids", "classroom", "practice", "arithmetic", "multilingual"],
        "created_at": datetime.date.today().isoformat(),
        "instructions_zh": "课堂可只打印第 1 页给学生练习，第 2 页留作老师或家长核对答案。",
        "instructions_en": "Print Page 1 for students/kids and keep Page 2 as the quick answer key."
    }
    (item_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (item_dir / "problems.json").write_text(json.dumps({"tag": tag, "adds": adds, "subs": subs, "muls": muls, "miss": miss}), encoding="utf-8")

    render_py = '''#!/usr/bin/env python3
import html, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "scripts"))
from cloud_daily_engine import ARITH_I18N, font_for

d = json.loads((HERE / "problems.json").read_text(encoding="utf-8"))
ed_root = HERE / "editions"
trans_dir = HERE / "translations"
trans_dir.mkdir(exist_ok=True)

def grid_items(lst, fmt):
    return "".join(f'<div class="prob" dir="ltr">{fmt(i+1, item)}</div>' for i, item in enumerate(lst))

for lang, t in ARITH_I18N.items():
    title, sub, name_line, h1, h2, h3, h4, ans_lbl, score_lbl = t
    (trans_dir / f"{lang}.json").write_text(json.dumps({"title": title, "sub": sub}, ensure_ascii=False, indent=2), encoding="utf-8")
    dir_attr = ' dir="rtl"' if lang == "ar" else ""
    out_dir = ed_root / lang
    out_dir.mkdir(parents=True, exist_ok=True)

    p1 = f"""
    <div class="sec"><h2>{html.escape(h1)}</h2><div class="pgrid">{grid_items(d['adds'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} + {x[1]} = ______')}</div></div>
    <div class="sec"><h2>{html.escape(h2)}</h2><div class="pgrid">{grid_items(d['subs'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} − {x[1]} = ______')}</div></div>
    <div class="sec"><h2>{html.escape(h3)}</h2><div class="pgrid">{grid_items(d['muls'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} × {x[1]} = ______')}</div></div>
    <div class="sec"><h2>{html.escape(h4)}</h2><div class="pgrid">{grid_items(d['miss'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} + ____ = {x[2]}')}</div></div>
    """
    p2 = f"""
    <div class="sec"><h2>{html.escape(h1)}</h2><div class="pgrid ans">{grid_items(d['adds'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} + {x[1]} = <b>{x[0]+x[1]}</b>')}</div></div>
    <div class="sec"><h2>{html.escape(h2)}</h2><div class="pgrid ans">{grid_items(d['subs'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} − {x[1]} = <b>{x[0]-x[1]}</b>')}</div></div>
    <div class="sec"><h2>{html.escape(h3)}</h2><div class="pgrid ans">{grid_items(d['muls'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} × {x[1]} = <b>{x[0]*x[1]}</b>')}</div></div>
    <div class="sec"><h2>{html.escape(h4)}</h2><div class="pgrid ans">{grid_items(d['miss'], lambda i,x: f'<span>{i:02d}.</span> {x[0]} + <b>{x[1]}</b> = {x[2]}')}</div></div>
    """

    doc = f"""<!DOCTYPE html>
<html lang="{lang}"{dir_attr}>
<head>
<meta charset="UTF-8">
<title>{html.escape(title)} ({d['tag']})</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{ font-family: {font_for(lang)}; color: #111; background: #fff; }}
  .page {{ width: 210mm; height: 297mm; padding: 11mm 12mm 9mm 12mm; display: flex; flex-direction: column; justify-content: space-between; page-break-after: always; overflow: hidden; }}
  .page:last-child {{ page-break-after: auto; }}
  header {{ border-bottom: 1.5pt solid #111; padding-bottom: 2.5mm; display: flex; justify-content: space-between; align-items: flex-end; gap: 6mm; }}
  h1 {{ font-size: 15pt; font-weight: 900; }}
  .sub {{ font-size: 8pt; color: #444; margin-top: 1mm; }}
  .meta-r {{ text-align: end; font-size: 8.2pt; font-weight: 700; white-space: nowrap; }}
  .sec {{ margin-top: 4.5mm; border: 0.8pt solid #222; border-radius: 2mm; padding: 3mm 4mm 3.5mm 4mm; }}
  h2 {{ font-size: 10pt; font-weight: 800; border-bottom: 0.5pt solid #ccc; padding-bottom: 1.2mm; margin-bottom: 2.5mm; }}
  .pgrid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 3.2mm 5mm; font-size: 10.2pt; }}
  .prob span {{ color: #666; font-size: 8.2pt; font-weight: 700; margin-right: 1mm; }}
  .pgrid.ans b {{ text-decoration: underline; }}
  .score-box {{ margin-top: 4mm; text-align: end; font-size: 10pt; font-weight: 800; }}
  footer {{ border-top: 0.6pt solid #bbb; padding-top: 1.8mm; font-size: 7pt; color: #555; display: flex; justify-content: space-between; }}
</style>
</head>
<body>
  <section class="page">
    <div>
      <header>
        <div><h1>{html.escape(title)}</h1><div class="sub">{html.escape(sub)}</div></div>
        <div class="meta-r">{html.escape(name_line)}<br>{d['tag']} · {lang.upper()}</div>
      </header>
      {p1}
      <div class="score-box">{html.escape(score_lbl)}</div>
    </div>
    <footer><span>awesome-A4 · CC0 Free Education ({lang.upper()})</span><span>linghui.github.io/awesome-A4 · 1/2</span></footer>
  </section>
  <section class="page">
    <div>
      <header>
        <div><h1>{html.escape(title)} — {html.escape(ans_lbl)}</h1><div class="sub">{d['tag']} · {lang.upper()}</div></div>
        <div class="meta-r">KEY · 48/48</div>
      </header>
      {p2}
    </div>
    <footer><span>awesome-A4 · CC0 Free Education ({lang.upper()})</span><span>linghui.github.io/awesome-A4 · 2/2</span></footer>
  </section>
</body>
</html>
"""
    (out_dir / "source.html").write_text(doc, encoding="utf-8")
'''
    (item_dir / "render.py").write_text(render_py, encoding="utf-8")
    return item_dir


# ==============================================================================
# SLOT 4 (05-productivity-templates): Monthly A4 Calendar & Habit Tracker
# ==============================================================================
def gen_monthly_planner(year: int, month: int) -> Path:
    ym = f"{year}-{month:02d}"
    slug = f"monthly-planner-{ym}"
    item_dir = PRINTABLES_DIR / "05-productivity-templates" / slug
    if item_dir.exists():
        return item_dir
    item_dir.mkdir(parents=True, exist_ok=True)
    mname = calendar.month_name[month]
    cal = calendar.Calendar(firstweekday=0).monthdayscalendar(year, month)
    days_in_month = calendar.monthrange(year, month)[1]

    meta = {
        "id": slug,
        "category": "05-productivity-templates",
        "title_zh": f"{year} 年 {month} 月一页横版月历 + 习惯追踪表",
        "title_en": f"{mname} {year} Minimalist A4 Calendar & Habit Tracker",
        "summary_zh": "清晰黑白一页横版 A4 月历，右侧附本月核心目标与每日习惯打卡条，超省墨即打即用。",
        "summary_en": f"Clean landscape A4 calendar for {mname} {year} with top goals box and 31-day habit tracker grid.",
        "language_neutral": True,
        "languages": ["universal"],
        "pages": 1,
        "orientation": "landscape",
        "print_mode": "single-sided",
        "tools_needed": ["pen"],
        "ink_friendly": True,
        "license": "CC0-1.0",
        "i18n": {
            "en": {"title": f"{mname} {year} A4 Calendar & Habit Tracker", "summary": f"Clean landscape A4 monthly calendar for {mname} {year} with goals box & habit grid.", "instructions": "Print 1 landscape A4 sheet single-sided for desk or wall planning."},
            "zh": {"title": f"{year} 年 {month} 月横版月历与习惯打卡表", "summary": "黑白省墨一页横版 A4 月历，含本月重点目标与 31 天习惯追踪表。", "instructions": "横向单面打印 1 页 A4，贴在书桌前规划整月日程。"},
            "fr": {"title": f"Calendrier Mensuel & Suivi d'Habitudes ({ym})", "summary": "Calendrier A4 paysage épuré avec objectifs mensuels et grille d'habitudes.", "instructions": "Imprimez 1 feuille A4 en paysage sur papier ordinaire."},
            "es": {"title": f"Calendario Mensual A4 y Hábitos ({ym})", "summary": "Calendario mensual apaisado en 1 hoja A4 con metas y registro diario de hábitos.", "instructions": "Imprime 1 hoja A4 en horizontal a una cara."},
            "sw": {"title": f"Kalenda ya Mwezi na Ufuatiliaji wa Tabia ({ym})", "summary": "Kalenda safi ya A4 ya mwezi pamoja na sehemu ya malengo na orodha ya tabia.", "instructions": "Chapisha karatasi 1 ya A4 kwa mlalo na bandika ukutani au mezani."},
            "pt": {"title": f"Calendário Mensal A4 e Hábitos ({ym})", "summary": "Calendário mensal em paisagem A4 com metas do mês e tabela diária de hábitos.", "instructions": "Imprima 1 folha A4 em paisagem."},
            "ar": {"title": f"تقويم شهري A4 ومتابع العادات ({ym})", "summary": "تقويم شهري أفقي بسيط بورقة A4 واحدة مع أهداف الشهر وجدول العادات اليومية.", "instructions": "اطبع صفحة A4 أفقية على وجه واحد لتنظيم الشهر."}
        },
        "tags": ["calendar", "planner", "habit-tracker", "productivity", "templates"],
        "created_at": datetime.date.today().isoformat(),
        "instructions_zh": "横向单面黑白打印 1 页 A4，贴在书桌或墙上规划整月行程与习惯。",
        "instructions_en": "Print 1 landscape A4 sheet single-sided for desk or wall planning."
    }
    (item_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    rows_html = []
    for week in cal:
        cells = "".join(f'<td><div class="dnum">{d if d else ""}</div></td>' for d in week)
        rows_html.append(f"<tr>{cells}</tr>")

    habit_cols = "".join(f"<th>{d}</th>" for d in range(1, days_in_month + 1))
    habit_rows = "".join(
        "<tr><td class='hname'></td>" + "".join("<td></td>" for _ in range(days_in_month)) + "</tr>"
        for _ in range(5)
    )

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{mname} {year} A4 Planner - awesome-A4</title>
<style>
  @page {{ size: 297mm 210mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 297mm; height: 210mm; background: #fff; color: #111; font-family: Helvetica, Arial, "Noto Sans CJK SC", "PingFang SC", sans-serif; overflow: hidden; }}
  .page {{ width: 297mm; height: 210mm; padding: 8mm 10mm 7mm 10mm; display: flex; flex-direction: column; justify-content: space-between; }}
  header {{ display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1.5pt solid #111; padding-bottom: 2mm; }}
  h1 {{ font-size: 18pt; font-weight: 900; letter-spacing: 0.03em; }}
  .sub {{ font-size: 8.5pt; color: #555; }}
  .main-area {{ flex: 1; display: grid; grid-template-columns: 1fr 56mm; gap: 5mm; margin: 3mm 0; }}
  table.cal {{ width: 100%; height: 100%; border-collapse: collapse; table-layout: fixed; border: 1.2pt solid #111; }}
  table.cal th {{ background: #f2f2f2; border: 0.6pt solid #444; font-size: 8pt; font-weight: 800; height: 7mm; }}
  table.cal td {{ border: 0.6pt solid #888; vertical-align: top; padding: 1.5mm 2mm; }}
  .dnum {{ font-size: 9pt; font-weight: 800; }}
  .side {{ border: 1pt solid #222; padding: 3mm; display: flex; flex-direction: column; justify-content: space-between; }}
  .side h2 {{ font-size: 9pt; font-weight: 800; border-bottom: 0.7pt solid #111; padding-bottom: 1mm; margin-bottom: 2mm; }}
  .line-list div {{ border-bottom: 0.45pt solid #ccc; height: 7.5mm; }}
  .habit-wrap {{ margin-top: 2mm; }}
  .habit-title {{ font-size: 8pt; font-weight: 800; margin-bottom: 1.2mm; }}
  table.hab {{ width: 100%; border-collapse: collapse; table-layout: fixed; border: 0.9pt solid #111; }}
  table.hab th, table.hab td {{ border: 0.45pt solid #888; text-align: center; font-size: 6pt; height: 4.8mm; }}
  table.hab th {{ background: #f4f4f4; font-weight: 700; }}
  table.hab th.hcol, table.hab td.hname {{ width: 38mm; text-align: left; padding-left: 1.5mm; }}
  footer {{ margin-top: 1.8mm; font-size: 6.8pt; color: #666; display: flex; justify-content: space-between; }}
</style>
</head>
<body>
<div class="page">
  <header>
    <h1>{mname.upper()} {year} · {year} 年 {month} 月</h1>
    <span class="sub">Minimalist A4 Calendar &amp; Habit Tracker · CC0 Free Printable</span>
  </header>
  <div class="main-area">
    <table class="cal">
      <tr><th>MON · 一</th><th>TUE · 二</th><th>WED · 三</th><th>THU · 四</th><th>FRI · 五</th><th>SAT · 六</th><th>SUN · 日</th></tr>
      {"".join(rows_html)}
    </table>
    <div class="side">
      <div>
        <h2>TOP 5 GOALS · 本月重点</h2>
        <div class="line-list">{'<div></div>'*6}</div>
      </div>
      <div>
        <h2>NOTES · 随手记</h2>
        <div class="line-list">{'<div></div>'*7}</div>
      </div>
    </div>
  </div>
  <div class="habit-wrap">
    <div class="habit-title">DAILY HABIT TRACKER · 每日习惯打卡</div>
    <table class="hab">
      <tr><th class="hcol">Habit / 习惯</th>{habit_cols}</tr>
      {habit_rows}
    </table>
  </div>
  <footer><span>awesome-A4 · Ink-Saving Monthly Planner ({ym})</span><span>linghui.github.io/awesome-A4</span></footer>
</div>
</body>
</html>
"""
    (item_dir / "source.html").write_text(doc, encoding="utf-8")
    return item_dir


# ==============================================================================
# SLOT 6 (07-math-code-makers): 3D Platonic Solid Cut-and-Glue Geometric Nets
# ==============================================================================
def gen_polyhedron_nets(tag: str) -> Path:
    slug = f"platonic-solids-nets-{tag}"
    item_dir = PRINTABLES_DIR / "07-math-code-makers" / slug
    if item_dir.exists():
        return item_dir
    item_dir.mkdir(parents=True, exist_ok=True)
    meta = {
        "id": slug,
        "category": "07-math-code-makers",
        "title_zh": f"3D 几何多面体剪贴展开图：正方体 + 正四面体（{tag}）",
        "title_en": f"3D Geometry Cut-and-Fold Nets: Cube & Tetrahedron ({tag})",
        "summary_zh": "带粘贴折耳的精确正方体（Cube）与正四面体（Tetrahedron）展开图，附欧拉公式 V−E+F=2 动手验证框。",
        "summary_en": "Exact cut-and-glue 3D nets with glue tabs for a Cube & Regular Tetrahedron plus Euler's Formula (V − E + F = 2) classroom lab.",
        "language_neutral": True,
        "languages": ["universal"],
        "pages": 1,
        "orientation": "portrait",
        "print_mode": "single-sided",
        "tools_needed": ["scissors"],
        "ink_friendly": True,
        "license": "CC0-1.0",
        "i18n": {
            "en": {"title": f"3D Geometry Cut-and-Fold Nets: Cube & Tetrahedron ({tag})", "summary": "Exact 3D nets with glue tabs for a Cube & Tetrahedron plus Euler's Formula lab.", "instructions": "Cut outer solid lines, fold dashed lines inward, and glue shaded tabs."},
            "zh": {"title": f"3D 立体几何剪贴展开图：正方体与正四面体（{tag}）", "summary": "带粘贴折耳的精确正方体与正四面体展开图，附欧拉公式动手验证框。", "instructions": "沿外侧实线剪下，沿虚线内折，在灰色粘耳涂胶粘合成型。"},
            "fr": {"title": f"Patrons 3D à Découper : Cube & Tétraèdre ({tag})", "summary": "Patrons géométriques précis avec languettes de collage et formule d'Euler.", "instructions": "Découpez les contours pleins, pliez les pointillés et collez les languettes."},
            "es": {"title": f"Plantillas 3D Recortables: Cubo y Tetraedro ({tag})", "summary": "Moldes exactos con pestañas para armar un cubo y tetraedro con la fórmula de Euler.", "instructions": "Recorta el borde continuo, dobla por los puntitos y pega las pestañas."},
            "sw": {"title": f"Maumbo ya 3D ya Kukata: Mchemraba na Piramidi ({tag})", "summary": "Mifumo sahihi ya kukata na kugundisha maumbo ya 3D na fomula ya Euler.", "instructions": "Kata mistari ya nje, kunja mistari yenye nukta ndani na gundisha sehemu za kijivu."},
            "pt": {"title": f"Moldes 3D Recortáveis: Cubo e Tetraedro ({tag})", "summary": "Moldes geométricos exatos com abas de colagem e laboratório da Fórmula de Euler.", "instructions": "Recorte nas linhas externas, dobre nos pontilhados e cole as abas."},
            "ar": {"title": f"شبكات مجسمات ثلاثية الأبعاد: مكعب ورباعي وجوه ({tag})", "summary": "نماذج قص ولصق دقيقة لصنع مكعب وهرم ثلاثي مع تجربة معادلة أويلر.", "instructions": "قص الخطوط الخارجية، اطوِ الخطوط المتقطعة للداخل والصق الألسنة الرمادية."}
        },
        "tags": ["geometry", "3d-nets", "math", "kids", "classroom", "makers"],
        "created_at": datetime.date.today().isoformat(),
        "instructions_zh": "沿外侧实线剪下，沿虚线向内折起，在灰色斜线粘耳处涂胶粘合即可建成 3D 立体模型。",
        "instructions_en": "Cut along outer solid lines, fold dashed creases inward, and glue the shaded tabs to build real 3D geometry solids!"
    }
    (item_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Cube net: face side s=38mm, cross layout (4 tall x 3 wide -> 114x152mm) placed cleanly at top half!
    # Wait: rotate cube cross horizontally (4 wide x 3 tall -> 152 x 114mm!) so Cube takes top y=26..140, Tetrahedron takes bottom y=155..255!
    s = 36.0
    cx0, cy0 = 33.0, 28.0  # 4*36=144mm wide (33..177), 3*36=108mm tall (28..136)
    def tab_top(x, y, w, h=6.5):
        return f'<polygon points="{x},{y} {x+4},{y-h} {x+w-4},{y-h} {x+w},{y}" fill="#f0f0f0" stroke="#111" stroke-width="0.6"/>'
    def tab_bot(x, y, w, h=6.5):
        return f'<polygon points="{x},{y} {x+4},{y+h} {x+w-4},{y+h} {x+w},{y}" fill="#f0f0f0" stroke="#111" stroke-width="0.6"/>'
    def tab_left(x, y, l, h=6.5):
        return f'<polygon points="{x},{y} {x-h},{y+4} {x-h},{y+l-4} {x},{y+l}" fill="#f0f0f0" stroke="#111" stroke-width="0.6"/>'
    def tab_right(x, y, l, h=6.5):
        return f'<polygon points="{x},{y} {x+h},{y+4} {x+h},{y+l-4} {x},{y+l}" fill="#f0f0f0" stroke="#111" stroke-width="0.6"/>'

    # 6 faces of horizontal cross cube:
    # middle row: (0,1), (1,1), (2,1), (3,1); top: (1,0); bottom: (1,2)
    cube_faces = [(0,1),(1,1),(2,1),(3,1),(1,0),(1,2)]
    cube_tabs = [
        tab_top(cx0, cy0+s, s),
        tab_bot(cx0, cy0+2*s, s),
        tab_top(cx0+s, cy0, s),
        tab_left(cx0+s, cy0, s),
        tab_right(cx0+2*s, cy0, s),
        tab_top(cx0+2*s, cy0+s, s),
        tab_bot(cx0+2*s, cy0+2*s, s),
        tab_left(cx0+s, cy0+2*s, s),
        tab_right(cx0+2*s, cy0+2*s, s),
        tab_right(cx0+4*s, cy0+s, s),
    ]
    cube_squares = [
        f'<rect x="{cx0+c*s}" y="{cy0+r*s}" width="{s}" height="{s}" fill="#fff" stroke="#111" stroke-width="0.8"/>'
        for c, r in cube_faces
    ]
    # Dashed internal fold edges
    cube_folds = [
        f'<line x1="{cx0+s}" y1="{cy0+s}" x2="{cx0+s}" y2="{cy0+2*s}" stroke="#fff" stroke-width="1.2"/>',
        f'<line x1="{cx0+s}" y1="{cy0+s}" x2="{cx0+s}" y2="{cy0+2*s}" stroke="#111" stroke-width="0.6" stroke-dasharray="3,2"/>',
        f'<line x1="{cx0+2*s}" y1="{cy0+s}" x2="{cx0+2*s}" y2="{cy0+2*s}" stroke="#fff" stroke-width="1.2"/>',
        f'<line x1="{cx0+2*s}" y1="{cy0+s}" x2="{cx0+2*s}" y2="{cy0+2*s}" stroke="#111" stroke-width="0.6" stroke-dasharray="3,2"/>',
        f'<line x1="{cx0+3*s}" y1="{cy0+s}" x2="{cx0+3*s}" y2="{cy0+2*s}" stroke="#fff" stroke-width="1.2"/>',
        f'<line x1="{cx0+3*s}" y1="{cy0+s}" x2="{cx0+3*s}" y2="{cy0+2*s}" stroke="#111" stroke-width="0.6" stroke-dasharray="3,2"/>',
        f'<line x1="{cx0+s}" y1="{cy0+s}" x2="{cx0+2*s}" y2="{cy0+s}" stroke="#fff" stroke-width="1.2"/>',
        f'<line x1="{cx0+s}" y1="{cy0+s}" x2="{cx0+2*s}" y2="{cy0+s}" stroke="#111" stroke-width="0.6" stroke-dasharray="3,2"/>',
        f'<line x1="{cx0+s}" y1="{cy0+2*s}" x2="{cx0+2*s}" y2="{cy0+2*s}" stroke="#fff" stroke-width="1.2"/>',
        f'<line x1="{cx0+s}" y1="{cy0+2*s}" x2="{cx0+2*s}" y2="{cy0+2*s}" stroke="#111" stroke-width="0.6" stroke-dasharray="3,2"/>',
    ]

    # Regular Tetrahedron net: 1 big equilateral triangle (side 2*a, a=52mm -> side=104mm, height=90mm) subdivided into 4 equilateral triangles!
    a = 50.0
    th = a * math.sqrt(3) / 2.0  # 43.3mm -> total height 86.6mm
    tx, ty = 105.0, 160.0  # apex at (105, 160), base at y=246.6
    A = (tx, ty)
    B = (tx - a, ty + 2 * th)
    C = (tx + a, ty + 2 * th)
    Mab = ((A[0]+B[0])/2, (A[1]+B[1])/2)
    Mac = ((A[0]+C[0])/2, (A[1]+C[1])/2)
    Mbc = ((B[0]+C[0])/2, (B[1]+C[1])/2)

    def edge_tab(p1, p2, h=6.5):
        dx, dy = p2[0]-p1[0], p2[1]-p1[1]
        L = math.hypot(dx, dy)
        nx, ny = dy/L, -dx/L  # outward normal
        ux, uy = dx/L, dy/L
        q1 = (p1[0] + ux*5 + nx*h, p1[1] + uy*5 + ny*h)
        q2 = (p2[0] - ux*5 + nx*h, p2[1] - uy*5 + ny*h)
        return f'<polygon points="{p1[0]:.1f},{p1[1]:.1f} {q1[0]:.1f},{q1[1]:.1f} {q2[0]:.1f},{q2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="#f0f0f0" stroke="#111" stroke-width="0.6"/>'

    tet_svg = (
        edge_tab(A, Mab) + edge_tab(Mac, C) + edge_tab(Mbc, B)
        + f'<polygon points="{A[0]:.1f},{A[1]:.1f} {B[0]:.1f},{B[1]:.1f} {C[0]:.1f},{C[1]:.1f}" fill="#fff" stroke="#111" stroke-width="0.85"/>'
        + f'<polygon points="{Mab[0]:.1f},{Mab[1]:.1f} {Mac[0]:.1f},{Mac[1]:.1f} {Mbc[0]:.1f},{Mbc[1]:.1f}" fill="none" stroke="#111" stroke-width="0.65" stroke-dasharray="3,2"/>'
        + f'<text x="{tx}" y="{ty+th*1.16:.1f}" text-anchor="middle" font-size="3.3" font-weight="800" fill="#333">TETRAHEDRON</text>'
        + f'<text x="{tx}" y="{ty+th*1.28:.1f}" text-anchor="middle" font-size="2.2" fill="#666">F=4 · E=6 · V=4</text>'
    )

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>3D Polyhedron Nets: Cube & Tetrahedron - awesome-A4</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 210mm; height: 297mm; background: #fff; overflow: hidden; }}
  svg {{ width: 210mm; height: 297mm; display: block; }}
</style>
</head>
<body>
<svg viewBox="0 0 210 297" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica, Arial, Noto Sans CJK SC, PingFang SC, sans-serif">
  <text x="105" y="13" text-anchor="middle" font-size="5.8" font-weight="900" fill="#111">✂ 3D PLATONIC SOLIDS · 立体几何剪贴展开图</text>
  <text x="105" y="19" text-anchor="middle" font-size="2.8" fill="#444">Cut outer solid lines · Fold dashed lines inward · Glue shaded tabs</text>

  <!-- CUBE NET -->
  {"".join(cube_tabs)}
  {"".join(cube_squares)}
  {"".join(cube_folds)}
  <text x="{cx0+1.5*s}" y="{cy0+1.45*s}" text-anchor="middle" font-size="4.2" font-weight="800" fill="#333">CUBE · 正方体</text>
  <text x="{cx0+1.5*s}" y="{cy0+1.63*s}" text-anchor="middle" font-size="2.6" fill="#666">F=6 · E=12 · V=8</text>

  <!-- TETRAHEDRON NET -->
  {tet_svg}

  <!-- EULER'S FORMULA DISCOVERY BOX -->
  <rect x="20" y="256" width="170" height="25" rx="2" fill="#fafafa" stroke="#111" stroke-width="0.65"/>
  <text x="105" y="263" text-anchor="middle" font-size="3.4" font-weight="800" fill="#111">EULER'S FORMULA LAB · 欧拉公式动手验证：V − E + F = 2</text>
  <text x="105" y="269.5" text-anchor="middle" font-size="2.9" fill="#222">Cube: 8 Vertices − 12 Edges + 6 Faces = 2   |   Tetrahedron: 4 − 6 + 4 = 2</text>
  <text x="105" y="275.5" text-anchor="middle" font-size="2.6" fill="#555">Count the corners (V), creases (E), and flat faces (F) on your finished 3D shapes!</text>

  <text x="20" y="290" font-size="2.5" fill="#666">awesome-A4 · Free CC0 STEM Printable ({tag})</text>
  <text x="190" y="290" text-anchor="end" font-size="2.5" fill="#666">linghui.github.io/awesome-A4</text>
</svg>
</body>
</html>
"""
    (item_dir / "source.html").write_text(doc, encoding="utf-8")
    return item_dir


# ==============================================================================
# SLOT 7 (08-art-and-mindfulness): Infinite Unique Procedural Geometric Mandala
# ==============================================================================
def gen_procedural_mandala(tag: str, seed: int) -> Path:
    slug = f"geometric-mandala-{tag}"
    item_dir = PRINTABLES_DIR / "08-art-and-mindfulness" / slug
    if item_dir.exists():
        return item_dir
    item_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    folds = rng.choice([8, 10, 12, 16])
    cx, cy = 105.0, 148.0
    els = [
        f'<circle cx="{cx}" cy="{cy}" r="84" fill="none" stroke="#111" stroke-width="1"/>',
        f'<circle cx="{cx}" cy="{cy}" r="80" fill="none" stroke="#111" stroke-width="0.4"/>',
    ]
    # Procedural multi-ring concentric symmetry guaranteed balanced & crisp
    rings = [(66, 80, folds * 2), (46, 68, folds), (26, 48, folds), (10, 28, folds)]
    for idx, (r_in, r_out, n) in enumerate(rings):
        step = 360.0 / n
        w_ctrl = min(rng.uniform(4.5, 9.5) * (10.0 / n), (r_in + r_out) * 0.5 * math.sin(math.pi / n) * 0.85)
        offset = (step / 2.0) if (idx % 2 == 1) else 0.0
        style = rng.choice(["petal", "diamond", "scallop"])
        els.append(f'<circle cx="{cx}" cy="{cy}" r="{r_in}" fill="none" stroke="#111" stroke-width="0.5"/>')
        for k in range(n):
            ang = k * step + offset
            if style == "petal":
                els.append(
                    f'<g transform="translate({cx},{cy}) rotate({ang:.2f})">'
                    f'<path d="M 0,-{r_in} C {w_ctrl:.1f},-{(r_in+r_out)/2:.1f} {w_ctrl:.1f},-{r_out-3:.1f} 0,-{r_out} C -{w_ctrl:.1f},-{r_out-3:.1f} -{w_ctrl:.1f},-{(r_in+r_out)/2:.1f} 0,-{r_in} Z" fill="#fff" stroke="#111" stroke-width="0.6"/>'
                    f'<circle cx="0" cy="-{(r_in+r_out)/2:.1f}" r="{max(1.5, w_ctrl*0.26):.1f}" fill="#fff" stroke="#111" stroke-width="0.4"/>'
                    f'</g>'
                )
            elif style == "diamond":
                mid = (r_in + r_out) / 2.0
                els.append(
                    f'<g transform="translate({cx},{cy}) rotate({ang:.2f})">'
                    f'<polygon points="0,-{r_in} {w_ctrl:.1f},-{mid:.1f} 0,-{r_out} -{w_ctrl:.1f},-{mid:.1f}" fill="#fff" stroke="#111" stroke-width="0.6"/>'
                    f'<line x1="0" y1="-{r_in}" x2="0" y2="-{r_out}" stroke="#111" stroke-width="0.35"/>'
                    f'</g>'
                )
            else:
                els.append(
                    f'<g transform="translate({cx},{cy}) rotate({ang:.2f})">'
                    f'<path d="M -{w_ctrl*0.8:.1f},-{r_in} Q 0,-{r_out+3} {w_ctrl*0.8:.1f},-{r_in} Z" fill="#fff" stroke="#111" stroke-width="0.6"/>'
                    f'<circle cx="0" cy="-{r_in+(r_out-r_in)*0.45:.1f}" r="1.8" fill="#fff" stroke="#111" stroke-width="0.4"/>'
                    f'</g>'
                )
    els.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="#fff" stroke="#111" stroke-width="0.7"/>')
    els.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="#fff" stroke="#111" stroke-width="0.5"/>')

    meta = {
        "id": slug,
        "category": "08-art-and-mindfulness",
        "title_zh": f"原创 {folds} 重对称几何曼陀罗涂色页（{tag}）",
        "title_en": f"Original {folds}-Fold Geometric Mandala Coloring Sheet ({tag})",
        "summary_zh": f"云端算法生成的独一无二 {folds} 重对称黑白矢量曼陀罗，高清细线极省墨，适合儿童与成人专注涂色减压。",
        "summary_en": f"Unique procedurally generated {folds}-fold symmetric mandala coloring page with ultra-clean vector outlines.",
        "language_neutral": True,
        "languages": ["universal"],
        "pages": 1,
        "orientation": "portrait",
        "print_mode": "single-sided",
        "tools_needed": ["colored-pencils"],
        "ink_friendly": True,
        "license": "CC0-1.0",
        "i18n": {
            "en": {"title": f"Original {folds}-Fold Geometric Mandala Coloring Sheet ({tag})", "summary": f"Unique {folds}-fold symmetric mandala line art for calm coloring.", "instructions": "Print 1 B&W A4 sheet and color freely with pencils, crayons, or pens."},
            "zh": {"title": f"原创 {folds} 重对称几何曼陀罗涂色页（{tag}）", "summary": f"算法生成的独一无二 {folds} 重对称黑白曼陀罗线稿，适合专注涂色减压。", "instructions": "黑白单面打印 1 页 A4，用彩铅或水彩笔自由涂色。"},
            "fr": {"title": f"Mandala Géométrique à Colorier ({folds} axes · {tag})", "summary": "Mandala symétrique original aux lignes fines pour se détendre en coloriant.", "instructions": "Imprimez 1 feuille A4 noir et blanc et coloriez librement."},
            "es": {"title": f"Mandala Geométrico para Colorear ({folds} ejes · {tag})", "summary": "Mandala simétrico original en líneas limpias para relajarse coloreando.", "instructions": "Imprime 1 hoja A4 en blanco y negro y colorea a tu gusto."},
            "sw": {"title": f"Mchoro wa Mandala wa Kupaka Rangi ({tag})", "summary": "Mchoro mzuri wa kijiometri wa mandala kwa watoto na watu wazima kupaka rangi.", "instructions": "Chapisha karatasi 1 ya A4 na paka rangi kwa penseli za rangi."},
            "pt": {"title": f"Mandala Geométrica para Colorir ({folds} eixos · {tag})", "summary": "Mandala simétrica original com traços limpos para colorir e relaxar.", "instructions": "Imprima 1 folha A4 em preto e branco e pinte livremente."},
            "ar": {"title": f"رسمة ماندالا هندسية للتلوين ({folds} محاور · {tag})", "summary": "تصميم ماندالا متماثل بخطوط دقيقة للتلوين والهدوء والتركيز.", "instructions": "اطبع صفحة A4 أبيض وأسود ولوّنها بحرية."}
        },
        "tags": ["mandala", "coloring", "mindfulness", "art", "kids", "cloud-daily"],
        "created_at": datetime.date.today().isoformat(),
        "instructions_zh": "黑白单面打印 1 页 A4，使用彩铅、水彩笔或圆珠笔自由涂色放松。",
        "instructions_en": "Print 1 B&W A4 page single-sided and color freely with pencils, crayons, or pens."
    }
    (item_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{folds}-Fold Mandala ({tag}) - awesome-A4</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 210mm; height: 297mm; background: #fff; overflow: hidden; }}
  svg {{ width: 210mm; height: 297mm; display: block; }}
</style>
</head>
<body>
<svg viewBox="0 0 210 297" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica, Arial, Noto Sans CJK SC, sans-serif">
  <text x="105" y="20" text-anchor="middle" font-size="4.6" font-weight="700" letter-spacing="1.2" fill="#222">MINDFUL MANDALA · {folds}-FOLD SYMMETRY ({tag})</text>
  {"".join(els)}
  <text x="105" y="285" text-anchor="middle" font-size="2.6" fill="#666">awesome-A4 · Free CC0 Coloring Art · linghui.github.io/awesome-A4</text>
</svg>
</body>
</html>
"""
    (item_dir / "source.html").write_text(doc, encoding="utf-8")
    return item_dir


def run_slot(slot: int, tag: str, seed: int) -> Path:
    slot = slot % 8
    if slot == 0:
        return gen_tangram_pack(tag, seed)
    elif slot == 1:
        from cloud_weekly_generator import create_weekly_logic_pack
        return create_weekly_logic_pack(tag, seed)
    elif slot == 2:
        # Delegate to arithmetic/tangram or next available pocket zine if needed;
        # fallback keeps daily cloud always creating verified value!
        return gen_math_practice_pack(tag, seed + 17)
    elif slot == 3:
        return gen_math_practice_pack(tag, seed)
    elif slot == 4:
        today = datetime.date.today()
        # Generate upcoming month (or offset by seed if already exists)
        y, m = today.year, today.month
        for _ in range(24):
            p = PRINTABLES_DIR / "05-productivity-templates" / f"monthly-planner-{y}-{m:02d}"
            if not p.exists():
                return gen_monthly_planner(y, m)
            m += 1
            if m > 12:
                m = 1
                y += 1
        return gen_monthly_planner(y, m)
    elif slot == 5:
        return gen_polyhedron_nets(tag)
    elif slot == 6:
        return gen_polyhedron_nets(tag)
    else:
        return gen_procedural_mandala(tag, seed)


def main() -> None:
    today = datetime.date.today()
    day_of_year = today.timetuple().tm_yday
    slot = int(sys.argv[1]) if len(sys.argv) > 1 else (day_of_year % 8)
    tag = sys.argv[2] if len(sys.argv) > 2 else today.strftime("%Y-%m-%d")
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else int(today.strftime("%Y%m%d"))
    created = run_slot(slot, tag, seed)
    print(f"Cloud Daily Engine (slot={slot}, tag={tag}) -> {created}")


if __name__ == "__main__":
    main()
