#!/usr/bin/env python3
"""Render a one-sheet stitched field notebook (landscape A4, four A5 pages)."""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
EDITIONS = HERE / "editions"
SHEET_W, SHEET_H = 297.0, 210.0
HALF = SHEET_W / 2
HOLES = [SHEET_H / 4, SHEET_H / 2, 3 * SHEET_H / 4]


def verify():
    assert abs(HALF * 2 - SHEET_W) < 1e-9
    assert HALF == 148.5
    assert HOLES == [52.5, 105.0, 157.5]
    assert len(HOLES) == 3
    # four A5 pages from one A4 sheet: 148.5 x 210 mm each
    assert abs(HALF - 148.5) < 1e-9 and SHEET_H == 210.0
    return {"pages": 4, "holes": 3}


def leaf_svg():
    return """<svg viewBox="0 0 60 44" width="42" height="31" xmlns="http://www.w3.org/2000/svg">
  <g fill="none" stroke="#111" stroke-linecap="round" stroke-linejoin="round">
    <path d="M6 40C18 26 28 16 50 6" stroke-width="1.1"/>
    <path d="M18 31c-7-1-10-6-6-10 5-1 10 2 11 7-1 2-3 3-5 3z" stroke-width="0.9"/>
    <path d="M28 22c-2-7 2-11 7-9 3 4 0 9-4 10-1 0-2 0-3-1z" stroke-width="0.9"/>
    <path d="M38 15c4-5 10-5 11 0-2 4-7 6-10 4-1-1-2-3-1-4z" stroke-width="0.9"/>
  </g>
</svg>"""


def stitch_svg():
    return """<svg viewBox="0 0 90 110" width="44mm" height="54mm" xmlns="http://www.w3.org/2000/svg">
  <g fill="none" stroke="#111" stroke-linecap="round" stroke-linejoin="round">
    <rect x="6" y="4" width="78" height="102" stroke-width="0.9"/>
    <line x1="45" y1="4" x2="45" y2="106" stroke-width="1.2" stroke-dasharray="2.4,2"/>
    <circle cx="45" cy="29" r="1.9" stroke-width="0.8"/>
    <circle cx="45" cy="55" r="1.9" stroke-width="0.8"/>
    <circle cx="45" cy="81" r="1.9" stroke-width="0.8"/>
    <path d="M45 29L45 55L45 81" stroke-width="0.7" stroke-dasharray="1.6,1.4"/>
    <path d="M12 18h22M56 92h22" stroke-width="0.5" stroke="#777"/>
  </g>
  <text x="52" y="32" font-size="5" fill="#333">1</text>
  <text x="52" y="58" font-size="5" fill="#333">2</text>
  <text x="52" y="84" font-size="5" fill="#333">3</text>
</svg>"""


def log_html(t):
    notes = "".join('<div class="rule"></div>' for _ in range(7))
    return f"""
    <div class="log">
      <div class="row">
        <div class="field"><span>{escape(t['log_date'])}</span><div class="line"></div></div>
        <div class="field"><span>{escape(t['log_place'])}</span><div class="line"></div></div>
        <div class="field"><span>{escape(t['log_weather'])}</span><div class="line"></div></div>
      </div>
      <div class="sketch"><span>{escape(t['log_sketch'])}</span></div>
      <div class="notes"><span>{escape(t['log_notes'])}</span>{notes}</div>
    </div>"""


CSS = """
@page{size:297mm 210mm;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#fff;color:#1b1b1b;font:10pt/1.38 'Noto Sans','Noto Sans CJK SC','PingFang SC','Noto Sans Arabic',sans-serif}
.sheet{width:297mm;height:210mm;display:flex;position:relative;overflow:hidden;page-break-after:always;direction:ltr}
.sheet:last-of-type{page-break-after:auto}
.half{width:148.5mm;height:210mm;padding:12mm 14mm;position:relative;overflow:hidden}
.cover{display:flex;flex-direction:column;justify-content:space-between}
.eyebrow{font-size:7.4pt;font-weight:700;letter-spacing:.14em;color:#333}
h1{font-size:30pt;line-height:1.05;margin:0;font-weight:700}
h2{font-size:11pt;margin:0 0 1.4mm;font-weight:700}
.sub{font-size:10.4pt;margin:3mm 0 0;color:#333}
.rule-top{border-top:1.2pt solid #111;margin:5mm 0 0;padding-top:3mm}
.namebox{font-size:9pt;color:#333}
.namebox div{border-bottom:.6pt solid #777;height:7mm;margin-bottom:2mm}
.back{display:flex;flex-direction:column}
.back .steps{font-size:8.4pt;line-height:1.36}
.back .steps ol{margin:0;padding-inline-start:4.6mm}
.back .steps li{margin-bottom:1.8mm}
.stitch{display:flex;gap:5mm;align-items:flex-start;margin:3mm 0}
.stitch svg{flex:none}
.license{font-size:7.4pt;color:#555;border-top:.5pt solid #bbb;padding-top:2mm;margin-top:auto}
.foldticks{position:absolute;left:0;top:0;width:297mm;height:210mm;pointer-events:none}
.tick{position:absolute;left:148.4mm;width:0;border-left:.4pt dashed #999;height:7mm}
.hole{position:absolute;left:147.55mm;width:1.9mm;height:1.9mm;border:.4pt solid #111;border-radius:50%}
.log{height:100%;display:flex;flex-direction:column;gap:4mm}
.row{display:flex;gap:5mm}
.field{flex:1}
.field span{font-size:8pt;font-weight:700;color:#333}
.field .line{border-bottom:.5pt solid #777;height:6mm}
.sketch{flex:1;border:.6pt solid #777;position:relative;min-height:70mm}
.sketch span{position:absolute;top:1.6mm;left:2mm;font-size:8pt;font-weight:700;color:#555}
.notes{flex:1;display:flex;flex-direction:column;justify-content:flex-end}
.notes span{font-size:8pt;font-weight:700;color:#555;margin-bottom:1mm}
.rule{border-bottom:.4pt solid #bbb;height:7.2mm}
html[dir=rtl] .half{direction:rtl;text-align:right}
html[dir=rtl] body{font-family:'Noto Sans Arabic','Geeza Pro','Noto Sans',sans-serif}
html[dir=rtl] .eyebrow{letter-spacing:0}
"""


def sheet1(t):
    return f"""
  <section class="sheet">
    <div class="half back"><h2>{escape(t['back_heading'])}</h2><div class="steps"><ol><li>{escape(t['step1'])}</li><li>{escape(t['step2'])}</li><li>{escape(t['step3'])}</li></ol></div>
      <div class="stitch">{stitch_svg()}<div class="license">AwesomeA4 · CC0 1.0<br>github.com/Linghui/awesome-A4</div></div>
      <div class="license">{escape(t['tag'])} · A5 · 4 pages</div>
    </div>
    <div class="half cover">
      <div><div class="eyebrow">{escape(t['cover_eyebrow'])}</div><div class="rule-top"></div></div>
      <div>{leaf_svg()}<h1>{escape(t['cover_title'])}</h1><p class="sub">{escape(t['cover_sub'])}</p></div>
      <div class="namebox"><div>{escape(t['name_label'])}</div><div>{escape(t['place_label'])}</div></div>
    </div>
    <div class="foldticks"><div class="tick" style="top:0"></div><div class="tick" style="bottom:0"></div></div>
  </section>"""


def sheet2(t):
    holes = "".join(f'<div class="hole" style="top:{y - 0.95:.2f}mm"></div>' for y in HOLES)
    return f"""
  <section class="sheet">
    <div class="half">{log_html(t)}</div>
    <div class="half">{log_html(t)}</div>
    <div class="foldticks"><div class="tick" style="top:0"></div><div class="tick" style="bottom:0"></div>{holes}</div>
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
{sheet1(t)}
{sheet2(t)}
</body>
</html>
"""
        out = EDITIONS / lang
        out.mkdir(parents=True, exist_ok=True)
        (out / "source.html").write_text(doc, encoding="utf-8")
    return metrics


if __name__ == "__main__":
    print(render())
