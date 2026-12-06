#!/usr/bin/env python3
"""Render 5-language Print-and-Fold Classic Dart Paper Airplane A4 sheets."""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"

TRANSLATIONS = {
    "en": {
        "model": "DART-01 · CLASSIC GLIDER",
        "subtitle": "Print at 100% on A4 · No scissors needed",
        "legend_title": "FOLD STEPS (1 → 6)",
        "steps": [
            "1. Fold in half lengthwise along Line 1, then unfold.",
            "2. Fold both top corners inward to center along Lines 2.",
            "3. Fold both new slanted edges to center along Lines 3.",
            "4. Fold plane in half backward (tuck flaps inside).",
            "5. Fold both wings down along Lines 5.",
            "6. Optional: bend tail winglets up along Lines 6."
        ],
        "trim_title": "FLIGHT TRIM TIPS",
        "trim_tips": [
            "• Dives too fast? Bend back edge of wings slightly UP.",
            "• Stalls & loops? Bend back edge of wings slightly DOWN.",
            "• Aim slightly upward and throw smoothly!"
        ],
        "valley": "Valley fold (inward)",
        "mountain": "Center spine fold",
        "wing_l": "LEFT WING",
        "wing_r": "RIGHT WING",
        "nose": "NOSE ▲"
    },
    "fr": {
        "model": "DART-01 · AVION EN PAPIER",
        "subtitle": "Imprimer à 100% sur A4 · Sans ciseaux",
        "legend_title": "ÉTAPES DE PLIAGE (1 → 6)",
        "steps": [
            "1. Plie en deux dans la longueur (Ligne 1), puis déplie.",
            "2. Rabats les deux coins du haut vers le centre (Lignes 2).",
            "3. Rabats encore les bords inclinés vers le centre (Lignes 3).",
            "4. Plie l'avion en deux vers l'arrière (rabats à l'intérieur).",
            "5. Abaisse les deux ailes le long des Lignes 5.",
            "6. Option : relève les petits ailerons (Lignes 6)."
        ],
        "trim_title": "RÉGLAGE DU VOL",
        "trim_tips": [
            "• Pique du nez ? Relève légèrement l'arrière des ailes.",
            "• Remonte trop vite ? Baisse légèrement l'arrière des ailes.",
            "• Lance doucement, droit devant toi !"
        ],
        "valley": "Pli vallée (vers soi)",
        "mountain": "Pli central",
        "wing_l": "AILE GAUCHE",
        "wing_r": "AILE DROITE",
        "nose": "NEZ ▲"
    },
    "sw": {
        "model": "DART-01 · NDEGE YA KARATASI",
        "subtitle": "Chapisha 100% kwa A4 · Hakuna mkasi",
        "legend_title": "HATUA ZA KUKUNJA (1 → 6)",
        "steps": [
            "1. Kunja katikati kwa urefu (Mstari 1), kisha fungua.",
            "2. Kunja pembe mbili za juu kuelekea katikati (Mistari 2).",
            "3. Kunja tena kingo mpya kuelekea katikati (Mistari 3).",
            "4. Kunja ndege katikati kuelekea nyuma.",
            "5. Kunja mabawa yote mawili chini (Mistari 5).",
            "6. Hiari: inua ncha za mabawa kidogo (Mistari 6)."
        ],
        "trim_title": "VIDOKEZO VYA KURUSHA",
        "trim_tips": [
            "• Ikishuka haraka: inua kidogo nyuma ya mabawa.",
            "• Ikipanda sana: shusha kidogo nyuma ya mabawa.",
            "• Rusha kwa upole kuelekea mbele!"
        ],
        "valley": "Mkunjo wa ndani",
        "mountain": "Mstari wa katikati",
        "wing_l": "BAWA LA KUSHOTO",
        "wing_r": "BAWA LA KULIA",
        "nose": "MBELE ▲"
    },
    "es": {
        "model": "DART-01 · AVIÓN DE PAPEL",
        "subtitle": "Imprimir al 100% en A4 · Sin tijeras",
        "legend_title": "PASOS DE PLEGADO (1 → 6)",
        "steps": [
            "1. Dobla a lo largo por la Línea 1 y vuelve a abrir.",
            "2. Dobla ambas esquinas superiores al centro (Líneas 2).",
            "3. Dobla otra vez los bordes inclinados al centro (Líneas 3).",
            "4. Dobla el avión por la mitad hacia atrás.",
            "5. Baja ambas alas doblando por las Líneas 5.",
            "6. Opcional: levanta los alerones por las Líneas 6."
        ],
        "trim_title": "AJUSTE DE VUELO",
        "trim_tips": [
            "• ¿Cae en picada? Sube un poco el borde trasero de las alas.",
            "• ¿Sube y frena? Baja un poco el borde trasero de las alas.",
            "• ¡Lánzalo suave y recto hacia adelante!"
        ],
        "valley": "Pliegue valle (hacia adentro)",
        "mountain": "Pliegue central",
        "wing_l": "ALA IZQUIERDA",
        "wing_r": "ALA DERECHA",
        "nose": "NARIZ ▲"
    },
    "zh": {
        "model": "DART-01 · 经典高速纸飞机",
        "subtitle": "A4 纸 100% 原比例打印 · 无需剪刀胶水",
        "legend_title": "折叠步骤（按 1 → 6 顺序）",
        "steps": [
            "1. 沿中轴「1」纵向对折压出折痕后展开。",
            "2. 将左上角和右上角分别沿线「2」向中线对折。",
            "3. 将新形成的左右斜边再沿线「3」向中线对折。",
            "4. 沿中轴「1」向背面合拢对折（折片收在内部）。",
            "5. 沿线「5」将左右机翼分别向外翻折压平。",
            "6. 可选：沿线「6」将翼尖微向上折起增加稳定度。"
        ],
        "trim_title": "飞行微调技巧",
        "trim_tips": [
            "• 机头扎地太快？将机翼后缘微微向上弯折一点。",
            "• 抬头失速翻跟头？将机翼后缘微微向下压一点。",
            "• 机翼保持微 Y 字形上反角，平推顺手送出飞得最远！"
        ],
        "valley": "谷折线（向内折）",
        "mountain": "中轴脊线",
        "wing_l": "左机翼 · LEFT",
        "wing_r": "右机翼 · RIGHT",
        "nose": "机头 ▲"
    },
}


def badge(cx: float, cy: float, text: str) -> str:
    return (
        f'<g transform="translate({cx},{cy})">'
        f'<circle cx="0" cy="0" r="3.6" fill="#fff" stroke="#111" stroke-width="0.6"/>'
        f'<text x="0" y="1.35" text-anchor="middle" font-size="3.8" font-weight="800" fill="#111">{html.escape(text)}</text>'
        f'</g>'
    )


def render_lang(lang: str, t: dict) -> str:
    steps_li = "".join(f"<li>{html.escape(s)}</li>" for s in t["steps"])
    tips_li = "".join(f"<li>{html.escape(s)}</li>" for s in t["trim_tips"])

    # Exact A4 210x297mm geometry:
    # Center: x=105
    # Step 2 (45 deg): (105,0)-(0,105) and (105,0)-(210,105)
    # Step 3 (22.5 deg): (105,0)-(0,253.5) and (105,0)-(210,253.5)
    #   On Step 3 line: at y=104, dx = 104 * tan(22.5°) = 43.08 -> x_L = 61.9, x_R = 148.1
    # Step 5 (wing fold): (105,16)-(83,297) and (105,16)-(127,297)
    # Step 6 (winglets): (14,220)-(14,297) and (196,220)-(196,297)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<title>{html.escape(t['model'])} - awesome-A4</title>
<style>
  @page {{ size: 210mm 297mm; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 210mm;
    height: 297mm;
    background: #fff;
    overflow: hidden;
    position: relative;
    font-family: "Noto Sans CJK SC", "PingFang SC", "Noto Sans", "Helvetica Neue", Arial, sans-serif;
  }}
  svg {{ display: block; width: 210mm; height: 297mm; }}
  .info-box {{
    position: absolute;
    background: #fff;
    border: 0.9pt solid #111;
    border-radius: 1.5mm;
    padding: 2.5mm 3mm;
    color: #111;
  }}
  .info-left {{ left: 6mm; top: 118mm; width: 68mm; }}
  .info-right {{ right: 6mm; top: 118mm; width: 68mm; }}
  .fo-title {{
    font-size: 8.5pt;
    font-weight: 800;
    border-bottom: 0.6pt solid #ccc;
    padding-bottom: 1.2mm;
    margin-bottom: 1.8mm;
  }}
  .fo-list {{
    list-style: none;
    font-size: 7pt;
    line-height: 1.45;
    color: #1a1a1a;
  }}
  .fo-list li {{
    margin-bottom: 1mm;
  }}
</style>
</head>
<body>
<svg viewBox="0 0 210 297" xmlns="http://www.w3.org/2000/svg">
  <!-- Subtle technical wing panel styling (pure B&W ink-saving) -->
  <polygon points="105,0 0,253.5 0,297 83,297 105,16" fill="#fafafa"/>
  <polygon points="105,0 210,253.5 210,297 127,297 105,16" fill="#fafafa"/>

  <!-- Aerodynamic decorative racing stripes along outer wings -->
  <line x1="105" y1="0" x2="10" y2="297" stroke="#e4e4e4" stroke-width="0.5"/>
  <line x1="105" y1="0" x2="200" y2="297" stroke="#e4e4e4" stroke-width="0.5"/>
  <line x1="25" y1="285" x2="77" y2="285" stroke="#111" stroke-width="1.2"/>
  <line x1="133" y1="285" x2="185" y2="285" stroke="#111" stroke-width="1.2"/>
  <line x1="25" y1="288" x2="77" y2="288" stroke="#111" stroke-width="0.45"/>
  <line x1="133" y1="288" x2="185" y2="288" stroke="#111" stroke-width="0.45"/>

  <!-- Step 1: Center Spine Line (x=105) -->
  <line x1="105" y1="0" x2="105" y2="295" stroke="#111" stroke-width="0.7" stroke-dasharray="6,2,1.2,2"/>

  <!-- Step 2: 45-degree corner folds -->
  <line x1="105" y1="0" x2="0" y2="105" stroke="#111" stroke-width="0.65" stroke-dasharray="3.5,2.2"/>
  <line x1="105" y1="0" x2="210" y2="105" stroke="#111" stroke-width="0.65" stroke-dasharray="3.5,2.2"/>

  <!-- Step 3: 22.5-degree dart nose folds -->
  <line x1="105" y1="0" x2="0" y2="253.5" stroke="#111" stroke-width="0.65" stroke-dasharray="3.5,2.2"/>
  <line x1="105" y1="0" x2="210" y2="253.5" stroke="#111" stroke-width="0.65" stroke-dasharray="3.5,2.2"/>

  <!-- Step 5: Wing folds (leaving 22mm fuselage keel at tail) -->
  <line x1="105" y1="16" x2="83" y2="297" stroke="#111" stroke-width="0.8" stroke-dasharray="4.5,2"/>
  <line x1="105" y1="16" x2="127" y2="297" stroke="#111" stroke-width="0.8" stroke-dasharray="4.5,2"/>

  <!-- Step 6: Optional winglet stabilizer folds -->
  <line x1="14" y1="220" x2="14" y2="297" stroke="#444" stroke-width="0.55" stroke-dasharray="2.5,2"/>
  <line x1="196" y1="220" x2="196" y2="297" stroke="#444" stroke-width="0.55" stroke-dasharray="2.5,2"/>

  <!-- Top Nose pill -->
  <rect x="94" y="13" width="22" height="5.8" rx="1" fill="#fff" stroke="#111" stroke-width="0.45"/>
  <text x="105" y="17" text-anchor="middle" font-size="3.1" font-weight="800" fill="#111">{html.escape(t['nose'])}</text>

  <!-- Step number badges placed accurately & unobstructed along each crease -->
  {badge(105, 58, "1")}
  {badge(105, 195, "4")}
  {badge(42, 63, "2")}
  {badge(168, 63, "2")}
  {badge(61.9, 104, "3")}
  {badge(148.1, 104, "3")}
  {badge(91.5, 192, "5")}
  {badge(118.5, 192, "5")}
  {badge(14, 252, "6")}
  {badge(196, 252, "6")}

  <!-- Wing graphic emblems -->
  <g transform="translate(46, 252)">
    <circle cx="0" cy="0" r="10.5" fill="none" stroke="#111" stroke-width="0.9"/>
    <circle cx="0" cy="0" r="6.8" fill="none" stroke="#111" stroke-width="0.5" stroke-dasharray="2,1.5"/>
    <polygon points="0,-5 1.4,-1.4 5,-1.4 2.1,1 3.2,4.6 0,2.4 -3.2,4.6 -2.1,1 -5,-1.4 -1.4,-1.4" fill="#111"/>
    <text x="0" y="16" text-anchor="middle" font-size="3.1" font-weight="800" letter-spacing="0.5" fill="#111">{html.escape(t['wing_l'])}</text>
  </g>
  <g transform="translate(164, 252)">
    <circle cx="0" cy="0" r="10.5" fill="none" stroke="#111" stroke-width="0.9"/>
    <circle cx="0" cy="0" r="6.8" fill="none" stroke="#111" stroke-width="0.5" stroke-dasharray="2,1.5"/>
    <polygon points="0,-5 1.4,-1.4 5,-1.4 2.1,1 3.2,4.6 0,2.4 -3.2,4.6 -2.1,1 -5,-1.4 -1.4,-1.4" fill="#111"/>
    <text x="0" y="16" text-anchor="middle" font-size="3.1" font-weight="800" letter-spacing="0.5" fill="#111">{html.escape(t['wing_r'])}</text>
  </g>

  <!-- Title top-left -->
  <g transform="translate(7, 8)">
    <rect x="0" y="0" width="66" height="17" fill="#fff" stroke="#111" stroke-width="0.65"/>
    <text x="3.5" y="6.2" font-size="3.5" font-weight="800" fill="#111">{html.escape(t['model'])}</text>
    <text x="3.5" y="10.8" font-size="2.45" fill="#444">{html.escape(t['subtitle'])}</text>
    <text x="3.5" y="14.8" font-size="2.1" fill="#666" font-family="monospace">awesome-A4 · CC0 ({lang.upper()})</text>
  </g>

  <!-- Line Legend top-right -->
  <g transform="translate(137, 8)">
    <rect x="0" y="0" width="66" height="17" fill="#fff" stroke="#111" stroke-width="0.65"/>
    <line x1="4" y1="6" x2="18" y2="6" stroke="#111" stroke-width="0.7" stroke-dasharray="3.5,2"/>
    <text x="21" y="7" font-size="2.55" fill="#111">{html.escape(t['valley'])}</text>
    <line x1="4" y1="12.2" x2="18" y2="12.2" stroke="#111" stroke-width="0.7" stroke-dasharray="6,2,1.2,2"/>
    <text x="21" y="13.2" font-size="2.55" fill="#111">{html.escape(t['mountain'])}</text>
  </g>

  <!-- Bottom center keel signature -->
  <rect x="85" y="289.5" width="40" height="4.5" fill="#fff"/>
  <text x="105" y="292.8" text-anchor="middle" font-size="2.3" fill="#555" font-family="monospace">github.com/Linghui/awesome-A4</text>
</svg>

<div class="info-box info-left">
  <div class="fo-title">{html.escape(t['legend_title'])}</div>
  <ul class="fo-list">{steps_li}</ul>
</div>

<div class="info-box info-right">
  <div class="fo-title">{html.escape(t['trim_title'])}</div>
  <ul class="fo-list">{tips_li}</ul>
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
    for lang, data in {**TRANSLATIONS, **additional}.items():
        (trans_dir / f"{lang}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        out_dir = EDITIONS / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        doc = render_lang(lang, data)
        if lang == "ar":
            doc = doc.replace("<html lang=\"ar\">", "<html lang=\"ar\" dir=\"rtl\">", 1)
            doc = doc.replace("</head>", "<style>"+'body{direction:ltr;}body{font-family:"Noto Sans Arabic","Noto Naskh Arabic","DejaVu Sans",sans-serif;}[dir=rtl]{letter-spacing:normal}.info-box,.fo-list{text-align:right;direction:rtl}.fo-list{padding-inline-start:0}.fo-list li{line-height:1.23;}svg text{letter-spacing:0}'+"</style></head>", 1)
        (out_dir / "source.html").write_text(doc, encoding="utf-8")


if __name__ == "__main__":
    main()
