#!/usr/bin/env python3
"""Render 5-language Kids Counting Cards + Multiplication & Fraction Circles Kit (2p A4)."""
import html
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

DATA = {
    "en": {
        "p1_title": "Visual Number & Counting Cards (1–12)",
        "p1_sub": "Cut along dashed lines · Count the dots, match cards, or combine two cards to practice addition!",
        "p2_title": "Multiplication Table & Hands-On Fraction Circles",
        "p2_sub": "Learn times tables (1–10) and cut out the fraction pies to compare sizes physically!",
        "mult_heading": "A. Multiplication Chart (1 × 1 to 10 × 10)",
        "frac_heading": "B. Cut-Out Fraction Circles (Compare: 1/2 = 2/4 = 3/6 = 4/8!)",
        "whole": "1 Whole",
        "words": ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"],
        "tip": "Teacher/Parent Tip: Ask kids to pick 2 number cards and count all the dots together to discover addition!"
    },
    "fr": {
        "p1_title": "Cartes de Nombres et de Comptage (1–12)",
        "p1_sub": "Découpe sur les pointillés · Compte les points et assemble deux cartes pour pratiquer l'addition !",
        "p2_title": "Table de Multiplication et Disques de Fractions",
        "p2_sub": "Apprends les tables (1–10) et découpe les fractions pour comparer les parts avec les mains !",
        "mult_heading": "A. Table de Multiplication (1 × 1 à 10 × 10)",
        "frac_heading": "B. Disques de Fractions à Découper (Compare : 1/2 = 2/4 = 3/6 = 4/8 !)",
        "whole": "1 Entier",
        "words": ["un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze"],
        "tip": "Astuce classe/famille : Tirez 2 cartes et comptez tous les points ensemble pour découvrir l'addition !"
    },
    "sw": {
        "p1_title": "Kadi za Namba na Kuhesabu (1–12)",
        "p1_sub": "Kata kwenye mistari yenye nukta · Hesabu nukta na unganisha kadi mbili kufanya mazoezi ya kujumlisha!",
        "p2_title": "Jedwali la Kuzidisha na Duara za Sehemu (Fractions)",
        "p2_sub": "Jifunze kuzidisha (1–10) na kata duara za sehemu kulinganisha ukubwa kwa mikono!",
        "mult_heading": "A. Jedwali la Kuzidisha (1 × 1 hadi 10 × 10)",
        "frac_heading": "B. Duara za Sehemu za Kukata (Linganisha: 1/2 = 2/4 = 3/6 = 4/8!)",
        "whole": "1 Kamili",
        "words": ["moja", "mbili", "tatu", "nne", "tano", "sita", "saba", "nane", "tisa", "kumi", "kumi na moja", "kumi na mbili"],
        "tip": "Kidokezo cha Mwalimu/Mzazi: Watoto wachague kadi 2 na kuhesabu nukta zote pamoja kujifunza kujumlisha!"
    },
    "es": {
        "p1_title": "Tarjetas Visuales de Números (1–12)",
        "p1_sub": "Recorta por los puntitos · ¡Cuenta los puntos y junta dos tarjetas para practicar sumas!",
        "p2_title": "Tabla de Multiplicar y Círculos de Fracciones",
        "p2_sub": "Practica las tablas (1–10) y recorta las fracciones para comparar partes con las manos.",
        "mult_heading": "A. Tabla de Multiplicar (1 × 1 hasta 10 × 10)",
        "frac_heading": "B. Círculos de Fracciones para Recortar (Compara: 1/2 = 2/4 = 3/6 = 4/8)",
        "whole": "1 Entero",
        "words": ["uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce"],
        "tip": "Consejo para aula o casa: ¡Elige 2 tarjetas y cuenta todos los puntos juntos para descubrir las sumas!"
    },
    "zh": {
        "p1_title": "儿童视觉识数与点数卡（1–12）",
        "p1_sub": "沿虚线剪成 12 张卡片 · 数一数圆点，任抽两张相加减，直观建立数感！",
        "p2_title": "乘法口诀表 + 可剪裁分数圆盘教具",
        "p2_sub": "一张纸搞定 1–10 乘法查询与动手分数拼图，剪下扇形直观比较分数大小！",
        "mult_heading": "A. 1–10 乘法速查表",
        "frac_heading": "B. 可剪裁分数圆盘教具（亲手拼一拼：1/2 = 2/4 = 3/6 = 4/8）",
        "whole": "1 整体",
        "words": ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "十一", "十二"],
        "tip": "亲子/课堂玩法：让小朋友任抽 2 张数字卡，一起数出两张卡片上的圆点总数，轻松理解加法！"
    }
}


def dots_svg(n: int) -> str:
    # Draw crisp countable dots in 2 rows (max 6 per row, grouped in 5s visually!)
    cols = 6 if n > 10 else 5
    rows = 2 if n > cols else 1
    step = 11.5
    w = cols * step + 6
    h = 2 * step + 6
    circles = []
    for i in range(n):
        r = i // cols
        c = i % cols
        cx = 3 + step / 2 + c * step
        cy = (h / 2) if rows == 1 else (3 + step / 2 + r * step)
        circles.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" fill="#111"/>')
    # Light 10-frame style boxes for first 10 or 12
    boxes = []
    total_slots = 12 if n > 10 else 10
    s_cols = 6 if n > 10 else 5
    for i in range(total_slots):
        r = i // s_cols
        c = i % s_cols
        bx = 3 + c * step + 0.8
        by = (h / 2 - step / 2 + 0.8) if rows == 1 and total_slots <= 5 else (3 + r * step + 0.8)
        if rows == 1:
            by = 3 + r * step + 0.8
        boxes.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{step-1.6:.1f}" height="{step-1.6:.1f}" rx="1.2" fill="none" stroke="#d4d4d4" stroke-width="0.5"/>')
    # Recompute circles with consistent 2-row ten/twelve frame so kids SEE structure (5+3=8)!
    circles = []
    for i in range(n):
        r = i // s_cols
        c = i % s_cols
        cx = 3 + step / 2 + c * step
        cy = 3 + step / 2 + r * step
        circles.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.5" fill="#111"/>')
    return f'<svg viewBox="0 0 {s_cols*step+6:.1f} {2*step+6:.1f}" style="width:100%;max-height:20mm;display:block;margin:0 auto;">{"".join(boxes)}{"".join(circles)}</svg>'


def fraction_circle_svg(parts: int, label_whole: str) -> str:
    r = 25
    cx = cy = 28
    els = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="#111" stroke-width="1.3"/>']
    if parts == 1:
        els.append(f'<text x="{cx}" y="{cy+2.5}" text-anchor="middle" font-size="7.5" font-weight="800" fill="#111">{html.escape(label_whole)}</text>')
    else:
        for k in range(parts):
            ang = math.radians(k * (360.0 / parts) - 90)
            x2 = cx + r * math.cos(ang)
            y2 = cy + r * math.sin(ang)
            els.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#111" stroke-width="0.8" stroke-dasharray="2.5,1.5"/>')
            mid = math.radians((k + 0.5) * (360.0 / parts) - 90)
            dist = r * (0.58 if parts <= 4 else 0.68)
            lx = cx + dist * math.cos(mid)
            ly = cy + dist * math.sin(mid)
            fs = 6.8 if parts <= 4 else (5.8 if parts <= 6 else 5.2)
            els.append(f'<text x="{lx:.1f}" y="{ly+2:.1f}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="#111">1/{parts}</text>')
    return f'<svg viewBox="0 0 56 56" style="width:36mm;height:36mm;display:block;margin:0 auto;">{"".join(els)}</svg>'


def mult_table_html() -> str:
    header = "<tr><th class='corner'>×</th>" + "".join(f"<th>{i}</th>" for i in range(1, 11)) + "</tr>"
    rows = []
    for r in range(1, 11):
        cells = [f"<th>{r}</th>"]
        for c in range(1, 11):
            cls = ' class="diag"' if r == c else ""
            cells.append(f"<td{cls}>{r*c}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    return f'<table class="mult">{header}{"".join(rows)}</table>'


def render_lang(lang: str, d: dict) -> str:
    cards_html = []
    for i in range(1, 13):
        word = d["words"][i - 1]
        cards_html.append(f"""
        <div class="num-card">
          <div class="num-big">{i}</div>
          <div class="num-word">{html.escape(word)}</div>
          <div class="num-dots">{dots_svg(i)}</div>
        </div>
        """)

    frac_circles = "".join(
        f'<div class="frac-item">{fraction_circle_svg(p, d["whole"])}</div>'
        for p in [1, 2, 3, 4, 6, 8]
    )

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<title>{html.escape(d['p1_title'])} - awesome-A4</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #fff;
    color: #111;
    font-family: "Noto Sans CJK SC", "PingFang SC", "Noto Sans", "Helvetica Neue", Arial, sans-serif;
  }}
  .page {{
    width: 210mm;
    height: 297mm;
    padding: 9mm 10mm 8mm 10mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    overflow: hidden;
  }}
  .page:last-child {{ page-break-after: auto; }}
  header {{
    border-bottom: 1.5pt solid #111;
    padding-bottom: 2.2mm;
    margin-bottom: 3mm;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
  }}
  header h1 {{ font-size: 14.5pt; font-weight: 800; }}
  header .sub {{ font-size: 7.8pt; color: #444; margin-top: 0.8mm; }}
  .tag {{ border: 1pt solid #111; padding: 0.8mm 2.2mm; font-size: 7.5pt; font-weight: 800; }}

  /* Page 1: 3x4 grid of counting cards */
  .cards-grid {{
    flex: 1;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: repeat(4, 1fr);
    border-top: 0.6pt dashed #555;
    border-left: 0.6pt dashed #555;
  }}
  .num-card {{
    border-right: 0.6pt dashed #555;
    border-bottom: 0.6pt dashed #555;
    padding: 3.5mm 4mm;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    position: relative;
  }}
  .num-card::before {{
    content: "";
    position: absolute;
    inset: 2mm;
    border: 0.8pt solid #111;
    border-radius: 2mm;
    pointer-events: none;
  }}
  .num-big {{
    font-size: 27pt;
    font-weight: 900;
    line-height: 1;
    margin-top: 1.2mm;
  }}
  .num-word {{
    font-size: 10pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #222;
    margin-bottom: 1mm;
  }}
  .num-dots {{ width: 88%; margin-bottom: 1.2mm; }}
  .tip-bar {{
    margin-top: 2.5mm;
    background: #f5f5f5;
    border-left: 2pt solid #111;
    padding: 1.8mm 3mm;
    font-size: 7.6pt;
    color: #222;
  }}

  /* Page 2: Multiplication table + Fraction circles */
  h2 {{ font-size: 10.5pt; font-weight: 800; margin: 2mm 0 2mm 0; }}
  table.mult {{
    width: 100%;
    border-collapse: collapse;
    table-layout: fixed;
    border: 1.4pt solid #111;
  }}
  table.mult th, table.mult td {{
    border: 0.5pt solid #888;
    text-align: center;
    height: 9.2mm;
    font-size: 9.5pt;
  }}
  table.mult th {{
    background: #efefef;
    font-weight: 800;
    border-bottom: 1pt solid #111;
  }}
  table.mult th.corner {{
    background: #111;
    color: #fff;
    font-size: 11pt;
  }}
  table.mult td.diag {{
    background: #f0f0f0;
    font-weight: 800;
  }}
  .frac-section {{
    margin-top: 4mm;
    border: 1pt dashed #666;
    border-radius: 2mm;
    padding: 3mm 4mm 4mm 4mm;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}
  .frac-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: repeat(2, 1fr);
    gap: 4mm;
    align-items: center;
    justify-items: center;
    flex: 1;
  }}
  footer {{
    margin-top: 2.5mm;
    border-top: 0.6pt solid #bbb;
    padding-top: 1.8mm;
    display: flex;
    justify-content: space-between;
    font-size: 7pt;
    color: #555;
  }}
</style>
</head>
<body>
  <section class="page">
    <header>
      <div>
        <h1>✂ {html.escape(d['p1_title'])}</h1>
        <div class="sub">{html.escape(d['p1_sub'])}</div>
      </div>
      <div class="tag">{d.get("kit", "MATH KIT")} · {lang.upper()}</div>
    </header>
    <div class="cards-grid">{"".join(cards_html)}</div>
    <div class="tip-bar">{html.escape(d['tip'])}</div>
    <footer>
      <span>awesome-A4 · {d.get("footer", "Free CC0 Educational Kit")} ({lang.upper()})</span>
      <span>github.com/Linghui/awesome-A4 · {d.get("page", "Page")} 1/2</span>
    </footer>
  </section>

  <section class="page">
    <header>
      <div>
        <h1>{html.escape(d['p2_title'])}</h1>
        <div class="sub">{html.escape(d['p2_sub'])}</div>
      </div>
      <div class="tag">{d.get("kit", "MATH KIT")} · {lang.upper()}</div>
    </header>
    <div>
      <h2>{html.escape(d['mult_heading'])}</h2>
      {mult_table_html()}
    </div>
    <div class="frac-section">
      <h2>✂ {html.escape(d['frac_heading'])}</h2>
      <div class="frac-grid">{frac_circles}</div>
    </div>
    <footer>
      <span>awesome-A4 · {d.get("footer", "Free CC0 Educational Kit")} ({lang.upper()})</span>
      <span>github.com/Linghui/awesome-A4 · {d.get("page", "Page")} 2/2</span>
    </footer>
  </section>
</body>
</html>
"""


def main() -> None:
    trans_dir = HERE / "translations"
    trans_dir.mkdir(exist_ok=True)
    # Additional editions are sourced from independently maintained locale files.
    additional = {file.stem: json.loads(file.read_text(encoding="utf-8"))
                  for file in trans_dir.glob("*.json") if file.stem not in DATA}
    for lang, d in {**DATA, **additional}.items():
        (trans_dir / f"{lang}.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_dir = EDITIONS / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        doc = render_lang(lang, d)
        if lang == "ar":
            doc = doc.replace("<html lang=\"ar\">", "<html lang=\"ar\" dir=\"rtl\">", 1)
            doc = doc.replace("</head>", "<style>"+'body{direction:ltr;}body{font-family:"Noto Sans Arabic","Noto Naskh Arabic","DejaVu Sans",sans-serif;}[dir=rtl]{letter-spacing:normal}h1,h2,.sub,.tip-bar{text-align:right;direction:rtl}.num-word{direction:rtl;letter-spacing:normal;}'+"</style></head>", 1)
            doc = doc.replace('MATH KIT', 'أنشطة الحساب')
            doc = doc.replace('Free CC0 Educational Kit', 'مادة تعليمية مجاناً وفق CC0')
            doc = doc.replace('Page 1/2', 'الصفحة 1 من 2')
            doc = doc.replace('Page 2/2', 'الصفحة 2 من 2')
        (out_dir / "source.html").write_text(doc, encoding="utf-8")


if __name__ == "__main__":
    main()
