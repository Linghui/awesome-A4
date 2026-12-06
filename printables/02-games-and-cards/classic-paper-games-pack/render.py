#!/usr/bin/env python3
"""Render 5-language 4-in-1 Two-Player Pen-and-Paper Games Sheet (1p A4)."""
import html
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

TRANSLATIONS = {
    "en": {
        "title": "4-in-1 Two-Player Paper Games",
        "subtitle": "Just print 1 A4 sheet & grab two pens — zero scissors, zero setup!",
        "g1_title": "1. Dots & Boxes",
        "g1_rule": "Take turns drawing 1 line between two neighboring dots. Complete a square to write your initial and take an extra turn. Most squares wins!",
        "g2_title": "2. Ultimate Tic-Tac-Toe",
        "g2_rule": "Play X or O inside a small board. The cell you pick sends your opponent to that matching big square! Win 3 big squares in a row.",
        "g3_title": "3. Gravity Four-in-a-Row",
        "g3_rule": "Play X or O, always marking the LOWEST empty circle in any column (like gravity!). First player to connect 4 in a row wins.",
        "g4_title": "4. Hex Connection (7×7)",
        "g4_rule": "Player 1 (●) connects TOP edge to BOTTOM edge. Player 2 (✕) connects LEFT edge to RIGHT edge. No draws are ever possible!",
        "top": "TOP ●",
        "bottom": "BOTTOM ●",
        "left": "LEFT ✕",
        "right": "RIGHT ✕",
        "score": "Score:  P1 ____  vs  P2 ____"
    },
    "fr": {
        "title": "4 Jeux Papier-Crayon pour 2 Joueurs",
        "subtitle": "1 seule feuille A4 + deux crayons — sans ciseaux, prêt à jouer !",
        "g1_title": "1. Pipopipette (Points et Boîtes)",
        "g1_rule": "Trace à tour de rôle 1 trait entre deux points voisins. Ferme un carré pour y écrire ton initiale et rejouer. Plus de carrés gagne !",
        "g2_title": "2. Morpion Ultime",
        "g2_rule": "Joue X ou O dans une petite grille. La case choisie envoie l'adversaire dans la grande case correspondante ! Aligne 3 grandes cases.",
        "g3_title": "3. Puissance 4 sur Papier",
        "g3_rule": "Écris X ou O dans le cercle vide le PLUS BAS d'une colonne (gravité !). Le premier à aligner 4 symboles gagne.",
        "g4_title": "4. Hex (7×7)",
        "g4_rule": "Joueur 1 (●) relie le HAUT au BAS. Joueur 2 (✕) relie la GAUCHE à la DROITE. Match nul impossible !",
        "top": "HAUT ●",
        "bottom": "BAS ●",
        "left": "GAUCHE ✕",
        "right": "DROITE ✕",
        "score": "Score :  J1 ____  vs  J2 ____"
    },
    "sw": {
        "title": "Michezo 4 ya Karatasi kwa Wachezaji 2",
        "subtitle": "Karatasi 1 ya A4 na kalamu mbili tu — hakuna mkasi, anza mara moja!",
        "g1_title": "1. Nukta na Visanduku (Dots & Boxes)",
        "g1_rule": "Chora mstari 1 kati ya nukta mbili jirani kwa zamu. Ukikamilisha mraba, andika herufi yako na upate zamu nyingine. Visanduku vingi hushinda!",
        "g2_title": "2. Tic-Tac-Toe Kubwa",
        "g2_rule": "Cheza X au O kwenye sanduku dogo. Nafasi unayochagua humpeleka mwenzako kwenye sanduku kubwa linalolingana! Shinda masanduku 3 mfululizo.",
        "g3_title": "3. Unganisha Nne (Chini kwenda Juu)",
        "g3_rule": "Andika X au O kwenye duara tupu la CHINI kabisa katika safu yoyote. Wa kwanza kuunganisha 4 mfululizo hushinda.",
        "g4_title": "4. Mchezo wa Hex (7×7)",
        "g4_rule": "Mchezaji 1 (●) anaunganisha JUU hadi CHINI. Mchezaji 2 (✕) anaunganisha KUSHOTO hadi KULIA. Hakuna sare!",
        "top": "JUU ●",
        "bottom": "CHINI ●",
        "left": "KUSHOTO ✕",
        "right": "KULIA ✕",
        "score": "Alama:  M1 ____  vs  M2 ____"
    },
    "es": {
        "title": "4 Juegos de Papel y Lápiz (2 Jugadores)",
        "subtitle": "Solo 1 hoja A4 y dos lápices — ¡sin tijeras y listo para jugar!",
        "g1_title": "1. Timbiriche (Puntos y Cajas)",
        "g1_rule": "Dibuja por turnos 1 línea entre dos puntos vecinos. Al cerrar un cuadrado escribe tu inicial y repite turno. ¡Gana quien haga más cajas!",
        "g2_title": "2. Tres en Raya Definitivo",
        "g2_rule": "Marca X u O en un tablero pequeño. La casilla elegida envía a tu rival al tablero grande equivalente. Gana 3 tableros grandes en línea.",
        "g3_title": "3. Cuatro en Línea (Gravedad)",
        "g3_rule": "Escribe X u O siempre en el círculo vacío MÁS BAJO de cualquier columna. Gana el primero que conecte 4 en línea.",
        "g4_title": "4. Conexión Hex (7×7)",
        "g4_rule": "Jugador 1 (●) conecta ARRIBA con ABAJO. Jugador 2 (✕) conecta IZQUIERDA con DERECHA. ¡Nunca hay empate!",
        "top": "ARRIBA ●",
        "bottom": "ABAJO ●",
        "left": "IZQ ✕",
        "right": "DER ✕",
        "score": "Puntos:  J1 ____  vs  J2 ____"
    },
    "zh": {
        "title": "一纸四玩：经典双人纸笔对战",
        "subtitle": "只需 1 张 A4 纸和两支笔——无需剪刀和棋子，随时随地开心对战！",
        "g1_title": "1. 点格棋（Dots & Boxes）",
        "g1_rule": "轮流在相邻两点间画一条短线；每围成一个小方格就写上自己的首字母并奖励多画一次。方格多者胜！",
        "g2_title": "2. 终极井字棋（Ultimate TTT）",
        "g2_rule": "在小棋盘中落子 X 或 O，你落下的小格位置决定了对手下一步必须去的大格！先连成 3 个大格者胜。",
        "g3_title": "3. 重力四子连线（Connect 4）",
        "g3_rule": "轮流在任意一列「最底部」的空圆圈里画 X 或 O（模拟重力下落），先将 4 子连成直线者胜。",
        "g4_title": "4. 六边形连线棋（Hex 7×7）",
        "g4_rule": "玩家一（●）目标连通「上下」两边；玩家二（✕）目标连通「左右」两边。永无和棋的烧脑神作！",
        "top": "上边 ●",
        "bottom": "下边 ●",
        "left": "左边 ✕",
        "right": "右边 ✕",
        "score": "比分：玩家一 ____  :  玩家二 ____"
    },
}


def dots_boxes_svg() -> str:
    cols, rows = 8, 7
    gap = 10.5
    pad = 6
    w = (cols - 1) * gap + pad * 2
    h = (rows - 1) * gap + pad * 2
    dots = []
    guides = []
    for r in range(rows):
        for c in range(cols):
            x = pad + c * gap
            y = pad + r * gap
            if c < cols - 1:
                guides.append(f'<line x1="{x}" y1="{y}" x2="{x+gap}" y2="{y}" stroke="#e2e2e2" stroke-width="0.35" stroke-dasharray="1.5,2"/>')
            if r < rows - 1:
                guides.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+gap}" stroke="#e2e2e2" stroke-width="0.35" stroke-dasharray="1.5,2"/>')
            dots.append(f'<circle cx="{x}" cy="{y}" r="1.35" fill="#111"/>')
    return f'<svg viewBox="0 0 {w} {h}" style="width:100%;max-height:74mm;display:block;margin:0 auto;">{"".join(guides)}{"".join(dots)}</svg>'


def ultimate_ttt_svg() -> str:
    size = 84
    cell = size / 9.0
    lines = []
    # Outer frame
    lines.append(f'<rect x="1" y="1" width="{size}" height="{size}" fill="none" stroke="#111" stroke-width="1.3"/>')
    for i in range(1, 9):
        pos = 1 + i * cell
        is_big = (i % 3 == 0)
        sw = 1.35 if is_big else 0.4
        col = "#111" if is_big else "#999"
        # Small lines slightly inset inside big boxes
        if is_big:
            lines.append(f'<line x1="{pos}" y1="1" x2="{pos}" y2="{1+size}" stroke="{col}" stroke-width="{sw}"/>')
            lines.append(f'<line x1="1" y1="{pos}" x2="{1+size}" y2="{pos}" stroke="{col}" stroke-width="{sw}"/>')
        else:
            for b in range(3):
                s = 1 + b * (size / 3) + 1.8
                e = 1 + (b + 1) * (size / 3) - 1.8
                lines.append(f'<line x1="{pos}" y1="{s}" x2="{pos}" y2="{e}" stroke="{col}" stroke-width="{sw}"/>')
                lines.append(f'<line x1="{s}" y1="{pos}" x2="{e}" y2="{pos}" stroke="{col}" stroke-width="{sw}"/>')
    return f'<svg viewBox="0 0 {size+2} {size+2}" style="width:74mm;max-width:100%;display:block;margin:0 auto;">{"".join(lines)}</svg>'


def connect4_svg() -> str:
    cols, rows = 7, 6
    step = 11.5
    pad_x, pad_y = 7, 6
    w = (cols - 1) * step + pad_x * 2
    h = (rows - 1) * step + pad_y * 2 + 5
    items = [f'<rect x="1" y="1" width="{w-2}" height="{h-6}" rx="2.5" fill="none" stroke="#111" stroke-width="1.1"/>']
    for r in range(rows):
        for c in range(cols):
            cx = pad_x + c * step
            cy = pad_y + r * step
            items.append(f'<circle cx="{cx}" cy="{cy}" r="4.3" fill="#fff" stroke="#222" stroke-width="0.75"/>')
    for c in range(cols):
        cx = pad_x + c * step
        items.append(f'<text x="{cx}" y="{h-0.8}" text-anchor="middle" font-size="3.2" fill="#555" font-weight="700">{c+1}</text>')
    return f'<svg viewBox="0 0 {w} {h}" style="width:100%;max-height:74mm;display:block;margin:0 auto;">{"".join(items)}</svg>'


def hex_board_svg(t: dict) -> str:
    n = 7
    r = 4.55  # hex radius
    dx = math.sqrt(3) * r
    dy = 1.5 * r
    ox = 12
    oy = 11
    polys = []
    for row in range(n):
        for col in range(n):
            cx = ox + col * dx + row * (dx / 2.0)
            cy = oy + row * dy
            pts = []
            for k in range(6):
                ang = math.radians(60 * k - 30)
                pts.append(f"{cx + r * math.cos(ang):.2f},{cy + r * math.sin(ang):.2f}")
            # Highlight border edges cleanly
            stroke_w = "0.7"
            polys.append(f'<polygon points="{" ".join(pts)}" fill="#fff" stroke="#111" stroke-width="{stroke_w}"/>')
    # Compute bounding box
    max_x = ox + (n - 1) * dx + (n - 1) * (dx / 2.0) + r + 11
    max_y = oy + (n - 1) * dy + r + 10
    # Thick visual edge bars for Top/Bottom (●) and Left/Right (✕)
    top_x1, top_x2 = ox - r * 0.5, ox + (n - 1) * dx + r * 0.5
    bot_x1 = ox + (n - 1) * (dx / 2.0) - r * 0.5
    bot_x2 = bot_x1 + (n - 1) * dx + r
    top_y = oy - r - 2.2
    bot_y = oy + (n - 1) * dy + r + 2.2
    edges = (
        f'<line x1="{top_x1:.1f}" y1="{top_y:.1f}" x2="{top_x2:.1f}" y2="{top_y:.1f}" stroke="#111" stroke-width="1.8"/>'
        f'<line x1="{bot_x1:.1f}" y1="{bot_y:.1f}" x2="{bot_x2:.1f}" y2="{bot_y:.1f}" stroke="#111" stroke-width="1.8"/>'
        f'<line x1="{ox-r-2.5:.1f}" y1="{oy-1:.1f}" x2="{bot_x1-r-2:.1f}" y2="{bot_y-r:.1f}" stroke="#111" stroke-width="1.2" stroke-dasharray="2.5,1.5"/>'
        f'<line x1="{top_x2+4.5:.1f}" y1="{oy-1:.1f}" x2="{bot_x2+4.5:.1f}" y2="{bot_y-r:.1f}" stroke="#111" stroke-width="1.2" stroke-dasharray="2.5,1.5"/>'
        f'<text x="{(top_x1+top_x2)/2:.1f}" y="{top_y-1.6:.1f}" text-anchor="middle" font-size="3.4" font-weight="800" fill="#111">{html.escape(t["top"])}</text>'
        f'<text x="{(bot_x1+bot_x2)/2:.1f}" y="{bot_y+4.2:.1f}" text-anchor="middle" font-size="3.4" font-weight="800" fill="#111">{html.escape(t["bottom"])}</text>'
        f'<text x="3.0" y="{max_y*0.62:.1f}" font-size="3.2" font-weight="800" fill="#111">{html.escape(t["left"])}</text>'
        f'<text x="{max_x-0.5:.1f}" y="{max_y*0.42:.1f}" text-anchor="end" font-size="3.2" font-weight="800" fill="#111">{html.escape(t["right"])}</text>'
    )
    return f'<svg viewBox="0 0 {max_x:.1f} {max_y:.1f}" style="width:100%;max-height:74mm;display:block;margin:0 auto;">{"".join(polys)}{edges}</svg>'


def render_lang(lang: str, t: dict) -> str:
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<title>{html.escape(t['title'])} - awesome-A4</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 210mm;
    height: 297mm;
    background: #fff;
    color: #111;
    font-family: "Noto Sans CJK SC", "PingFang SC", "Noto Sans", "Helvetica Neue", Arial, sans-serif;
    overflow: hidden;
  }}
  .page {{
    width: 210mm;
    height: 297mm;
    padding: 9mm 10mm 8mm 10mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  header {{
    border-bottom: 1.5pt solid #111;
    padding-bottom: 2.2mm;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
  }}
  header h1 {{ font-size: 15.5pt; font-weight: 800; }}
  header .sub {{ font-size: 8pt; color: #444; margin-top: 0.8mm; }}
  .badge {{ border: 1pt solid #111; padding: 1mm 2.5mm; font-size: 8pt; font-weight: 800; }}
  .grid {{
    flex: 1;
    display: grid;
    grid-template-columns: 1fr 1fr;
    grid-template-rows: 1fr 1fr;
    gap: 5mm;
    margin: 4mm 0 3mm 0;
  }}
  .game-box {{
    border: 1pt solid #111;
    border-radius: 2mm;
    padding: 3.5mm 4mm 3mm 4mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .game-box h2 {{
    font-size: 10.5pt;
    font-weight: 800;
    margin-bottom: 1mm;
  }}
  .rule {{
    font-size: 6.9pt;
    line-height: 1.38;
    color: #333;
    margin-bottom: 2.2mm;
    min-height: 9.5mm;
  }}
  .board {{
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .score {{
    border-top: 0.5pt dashed #888;
    padding-top: 1.5mm;
    margin-top: 1.8mm;
    font-size: 7.2pt;
    color: #333;
    text-align: center;
    font-weight: 600;
  }}
  footer {{
    border-top: 0.7pt solid #bbb;
    padding-top: 1.8mm;
    display: flex;
    justify-content: space-between;
    font-size: 7pt;
    color: #555;
  }}
</style>
</head>
<body>
<div class="page">
  <header>
    <div>
      <h1>{html.escape(t['title'])}</h1>
      <div class="sub">{html.escape(t['subtitle'])}</div>
    </div>
    <div class="badge">{t.get("players_label", "2 PLAYERS")} · {lang.upper()}</div>
  </header>
  <div class="grid">
    <div class="game-box">
      <div><h2>{html.escape(t['g1_title'])}</h2><div class="rule">{html.escape(t['g1_rule'])}</div></div>
      <div class="board">{dots_boxes_svg()}</div>
      <div class="score">{html.escape(t['score'])}</div>
    </div>
    <div class="game-box">
      <div><h2>{html.escape(t['g2_title'])}</h2><div class="rule">{html.escape(t['g2_rule'])}</div></div>
      <div class="board">{ultimate_ttt_svg()}</div>
      <div class="score">{html.escape(t['score'])}</div>
    </div>
    <div class="game-box">
      <div><h2>{html.escape(t['g3_title'])}</h2><div class="rule">{html.escape(t['g3_rule'])}</div></div>
      <div class="board">{connect4_svg()}</div>
      <div class="score">{html.escape(t['score'])}</div>
    </div>
    <div class="game-box">
      <div><h2>{html.escape(t['g4_title'])}</h2><div class="rule">{html.escape(t['g4_rule'])}</div></div>
      <div class="board">{hex_board_svg(t)}</div>
      <div class="score">{html.escape(t['score'])}</div>
    </div>
  </div>
  <footer>
    <span>awesome-A4 · {t.get("footer", "Free CC0 Printable")} ({lang.upper()})</span>
    <span>github.com/Linghui/awesome-A4 · {t.get("share", "Print, play & share freely!")}</span>
  </footer>
</div>
</body>
</html>
"""


def main() -> None:
    trans_dir = HERE / "translations"
    trans_dir.mkdir(exist_ok=True)
    # Additional editions are sourced from independently maintained locale files.
    additional = {file.stem: json.loads(file.read_text(encoding="utf-8"))
                  for file in trans_dir.glob("*.json") if file.stem not in TRANSLATIONS}
    for lang, t in {**TRANSLATIONS, **additional}.items():
        (trans_dir / f"{lang}.json").write_text(json.dumps(t, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_dir = EDITIONS / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        doc = render_lang(lang, t)
        if lang == "ar":
            doc = doc.replace("<html lang=\"ar\">", "<html lang=\"ar\" dir=\"rtl\">", 1)
            doc = doc.replace("</head>", "<style>"+'body{direction:ltr;}body{font-family:"Noto Sans Arabic","Noto Naskh Arabic","DejaVu Sans",sans-serif;}[dir=rtl]{letter-spacing:normal}h1,h2,.rule,.sub,.score{text-align:right;direction:rtl}'+"</style></head>", 1)
            doc = doc.replace('Free CC0 Printable', 'مادة للطباعة مجاناً وفق CC0')
            doc = doc.replace('Print, play &amp; share freely!', 'اطبع والعب وشارك!')
            doc = doc.replace('Print, play & share freely!', 'اطبع والعب وشارك!')
        (out_dir / "source.html").write_text(doc, encoding="utf-8")


if __name__ == "__main__":
    main()
